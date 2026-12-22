#!/usr/bin/env python3
"""Export the roadmap of Chemistry 3.0 to roadmap.yaml, and check it.

The master catalogue is the DATA block of docs/plan/roadmap/tools/catalogue.py: one line for each volume. Each
volume also has a block in its shelf file (S-school.md, F-foundations.md, ...): a level-3 heading
"### <code> <title>" followed by one fenced YAML block. This script reads the blocks, checks that they agree with
the catalogue, and writes the catalogue roadmap.yaml at the root of the handbook.

usage:
  uv run --with pyyaml python tools/roadmap_export.py export [ROADMAP_DIR] [-o roadmap.yaml] [--series FILE]
  uv run --with pyyaml python tools/roadmap_export.py check  [ROADMAP_DIR] [--yaml roadmap.yaml] [--series FILE]

ROADMAP_DIR defaults to docs/plan/roadmap. `check` validates the blocks (fields, levels, sections of Chemical Abstracts, unique
codes, the state of graduate and research volumes, prerequisites that exist and respect the level order, no
cycles), checks that each block agrees with the catalogue (code, title, slug, level, year or grades, pages,
prerequisites, the volumes of Math 3.0 and Physics 3.0, the sections of Chemical Abstracts), and, when the file given by --yaml exists, fails if it differs from what
`export` would write.

`export` also writes the `volumes` and `slugs` of content/series.yaml, in the order of roadmap.yaml, and keeps
its title, author and licence. `check` fails when that file differs from what `export` would write.

A volume of the catalogue whose shelf file has no block yet is exported from its line, with the status `planned`, and
the first line of the output names it.

The other checks of the roadmap (redundant prerequisites, the codes of the sister handbooks, coverage, generated
tables) run with `catalogue.py check`, `catalogue.py coverage` and `regen.py --check` in docs/plan/roadmap/tools.
"""

import argparse
import glob
import importlib.util
import json
import os
import re
import sys

import yaml

LEVELS = ["elementary", "middle", "high", "undergraduate", "graduate", "research"]
RANK = {level: i for i, level in enumerate(LEVELS)}
STATUSES = {"planned", "writing", "review", "released", "redirect", "withdrawn"}
REQUIRED = ["code", "title", "slug", "shelf", "level", "prereqs", "math3", "phys3", "cas", "pages", "status"]
HEAD = re.compile(r"^### ([A-Z]\d+) (.+?)\s*$")
CODE = re.compile(r"^[A-Z]\d+$")
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SISTER = {"math3": re.compile(r"^math3:[A-Z]\d+$"), "phys3": re.compile(r"^physics3:[A-Z]\d+$")}
STATE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
HEADER = """\
# The catalogue of the volumes of Chemistry 3.0.
# Generated from docs/plan/roadmap/tools/catalogue.py and the YAML blocks of docs/plan/roadmap/<shelf>.md
# by tools/roadmap_export.py. Do not edit by hand: change the catalogue and the shelf file, then run
#   uv run --with pyyaml python tools/roadmap_export.py export
# docs/roadmap.md explains the fields.
"""


def load_catalogue(root):
    """The module catalogue.py of the roadmap folder."""
    path = os.path.join(root, "tools", "catalogue.py")
    spec = importlib.util.spec_from_file_location("catalogue", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parse(root):
    """Return ({code: block}, [problems]) for the shelf files in root."""
    vols, errs = {}, []
    paths = sorted(glob.glob(os.path.join(root, "[A-Z]-*.md")))
    if not paths:
        errs.append(f"{root}: no shelf files")
    for path in paths:
        name = os.path.basename(path)
        with open(path, encoding="utf-8") as f:
            lines = f.read().split("\n")
        i = 0
        while i < len(lines):
            m = HEAD.match(lines[i])
            if not m:
                i += 1
                continue
            code, title = m.group(1), m.group(2)
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j >= len(lines) or lines[j].strip() != "```yaml":
                errs.append(f"{name}:{i + 1}: {code}: no yaml block after the heading")
                i += 1
                continue
            k = j + 1
            while k < len(lines) and lines[k].strip() != "```":
                k += 1
            try:
                d = yaml.safe_load("\n".join(lines[j + 1 : k])) or {}
            except yaml.YAMLError as e:
                errs.append(f"{name}:{j + 1}: {code}: bad yaml: {e}")
                i = k + 1
                continue
            d["_head_code"], d["_head_title"], d["_where"] = code, title, f"{name}:{i + 1}"
            if code in vols:
                errs.append(f"{name}:{i + 1}: code {code} given twice (also {vols[code]['_where']})")
            vols[code] = d
            i = k + 1
    return vols, errs


def check(vols, cat):
    """Return the problems of the blocks, and the differences between the blocks and the catalogue."""
    errs = []
    files = cat.FILES
    for c, d in vols.items():
        w = f"{d['_where']}: {c}"
        for f in REQUIRED:
            if f not in d:
                errs.append(f"{w}: missing field {f}")
        if d.get("code") != d["_head_code"]:
            errs.append(f"{w}: code field {d.get('code')} differs from the heading")
        if not CODE.match(c) or c[0] not in cat.SHELVES:
            errs.append(f"{w}: bad code")
        elif d["_where"].split(":")[0] != files[c[0]]:
            errs.append(f"{w}: the block is not in the shelf file {files[c[0]]}")
        if d.get("shelf") != c[0]:
            errs.append(f"{w}: shelf {d.get('shelf')} differs from the code")
        if d.get("title") != d["_head_title"]:
            errs.append(f"{w}: title differs from the heading")
        if not SLUG.match(str(d.get("slug", ""))):
            errs.append(f"{w}: bad slug {d.get('slug')!r}")
        if d.get("status") not in STATUSES:
            errs.append(f"{w}: unknown status {d.get('status')}")
        if not isinstance(d.get("pages"), int) or d["pages"] <= 0:
            errs.append(f"{w}: pages must be a positive integer")
        for field, form, example in (("math3", SISTER["math3"], "math3:N1"), ("phys3", SISTER["phys3"], "physics3:T1")):
            for m in d.get(field) or []:
                if not form.match(str(m)):
                    errs.append(f"{w}: bad code {m!r} in {field} (write {example})")
        for n in d.get("cas") or []:
            if n not in cat.CAS:
                errs.append(f"{w}: unknown section {n!r} of Chemical Abstracts")
        lv = d.get("level")
        if lv not in RANK:
            errs.append(f"{w}: unknown level {lv}")
            continue
        state = d.get("state")
        if state is not None and not STATE.match(str(state)):
            errs.append(f"{w}: state must be YYYY-MM, not {state!r}")
        if lv in ("graduate", "research") and d.get("status") != "planned" and state is None:
            errs.append(f"{w}: a {lv} volume with status {d.get('status')} needs state: YYYY-MM")
        if lv == "undergraduate" and d.get("year") not in (1, 2, 3, 4):
            errs.append(f"{w}: undergraduate volume without year 1 to 4")
        if lv != "undergraduate" and d.get("year") is not None:
            errs.append(f"{w}: year on a {lv} volume")
        if lv in ("elementary", "middle", "high") and not d.get("grades"):
            errs.append(f"{w}: school volume without grades")
        if lv not in ("elementary", "middle", "high") and d.get("grades"):
            errs.append(f"{w}: grades on a {lv} volume")
        for p in d.get("prereqs") or []:
            if p not in vols:
                errs.append(f"{w}: unknown prerequisite {p}")
                continue
            q = vols[p]
            ql = q.get("level")
            if ql not in RANK:
                continue
            if RANK[ql] > RANK[lv]:
                errs.append(f"{w}: prerequisite {p} has a higher level ({ql} > {lv})")
            elif ql == lv == "undergraduate" and (q.get("year") or 0) > (d.get("year") or 0):
                errs.append(f"{w}: prerequisite {p} has a later year ({q.get('year')} > {d.get('year')})")
    errs += cycles(vols)
    errs += agree(vols, cat)
    return errs


def fill(vols, cat):
    """Add each volume of the catalogue that has no block yet, from its line. Return the codes."""
    missing = [v for v in cat.load() if v["code"] not in vols]
    for v in missing:
        c = v["code"]
        vols[c] = {**v, "slug": cat.slug(v["title"]), "shelf": c[0], "status": "planned",
                   "_head_code": c, "_head_title": v["title"], "_where": f"{cat.FILES[c[0]]}:0"}
    return [v["code"] for v in missing]


def cycles(vols):
    errs, color = [], {}

    def visit(c, stack):
        color[c] = 1
        for p in vols[c].get("prereqs") or []:
            if p not in vols:
                continue
            if color.get(p) == 1:
                errs.append("cycle: " + " -> ".join(stack + [c, p]))
            elif not color.get(p):
                visit(p, stack + [c])
        color[c] = 2

    for c in sorted(vols):
        if not color.get(c):
            visit(c, [])
    return errs


def agree(vols, cat):
    """The differences between the shelf files and the master catalogue."""
    errs = []
    master = {v["code"]: v for v in cat.load()}
    for c, d in vols.items():
        v = master.get(c)
        w = f"{d['_where']}: {c}"
        if v is None:
            errs.append(f"{w}: a block for a volume that is not in the catalogue")
            continue
        want = {
            "title": v["title"],
            "slug": cat.slug(v["title"]),
            "level": v["level"],
            "year": v.get("year"),
            "grades": v.get("grades"),
            "pages": v["pages"],
            "prereqs": v["prereqs"],
            "math3": v["math3"],
            "phys3": v["phys3"],
            "cas": v["cas"],
        }
        for k, x in want.items():
            got = d.get(k)
            if k in ("prereqs", "math3", "phys3", "cas"):
                got = got or []
            if got != x:
                errs.append(f"{w}: {k} is {got!r} in the shelf file and {x!r} in the catalogue")
    return errs


def scalar(v):
    """Write one scalar as YAML: plain when that is safe, else double-quoted (JSON is valid YAML)."""
    if isinstance(v, bool) or v is None:
        raise ValueError(f"unexpected value {v!r}")
    if isinstance(v, int):
        return str(v)
    s = str(v)
    plain = re.fullmatch(r"[A-Za-z][A-Za-z0-9 ,.'()+/-]*", s) and not s.endswith(" ")
    if plain and yaml.safe_load(s) == s:
        return s
    return json.dumps(s, ensure_ascii=False)


def flow(values):
    return "[" + ", ".join(scalar(v) for v in values) + "]"


def order_key(cat):
    shelves = list(cat.SHELVES)
    return lambda c: (shelves.index(c[0]) if c[0] in shelves else 99, int(c[1:]) if c[1:].isdigit() else 0)


def render(vols, cat):
    key = order_key(cat)
    out = [HEADER]
    out.append("shelves:")
    for s, name in cat.SHELVES.items():
        out.append(f"  {s}: {scalar(name)}")
    out.append("")
    out.append("levels: " + flow(LEVELS))
    out.append("")
    out.append("volumes:")
    for c in sorted(vols, key=key):
        d = vols[c]
        out.append(f"  - code: {c}")
        out.append(f"    title: {scalar(d['title'])}")
        out.append(f"    slug: {d['slug']}")
        out.append(f"    shelf: {c[0]}")
        out.append(f"    level: {d['level']}")
        if d.get("year") is not None:
            out.append(f"    year: {d['year']}")
        if d.get("grades"):
            out.append(f"    grades: {flow(d['grades'])}")
        out.append(f"    budget: {d['pages']}")
        out.append(f"    prerequisites: {flow(d.get('prereqs') or [])}")
        out.append(f"    math3: {flow([m.removeprefix('math3:') for m in d.get('math3') or []])}")
        out.append(f"    phys3: {flow([m.removeprefix('physics3:') for m in d.get('phys3') or []])}")
        out.append(f"    cas: {flow(d.get('cas') or [])}")
        out.append(f"    status: {d['status']}")
        if d.get("state"):
            out.append(f"    state: {scalar(str(d['state']))}")
    text = "\n".join(out) + "\n"
    verify(vols, text, key)
    return text


def verify(vols, text, key):
    """Load the rendered text back and compare it with the blocks, so the writer cannot drift."""
    data = yaml.safe_load(text)
    got = {v["code"]: v for v in data["volumes"]}
    assert list(got) == sorted(vols, key=key)
    for c, d in vols.items():
        v = got[c]
        assert v["title"] == d["title"] and v["slug"] == d["slug"] and v["level"] == d["level"], c
        assert v["budget"] == d["pages"] and v["prerequisites"] == (d.get("prereqs") or []), c
        assert ["math3:" + str(x) for x in v["math3"]] == [str(x) for x in d.get("math3") or []], c
        assert ["physics3:" + str(x) for x in v["phys3"]] == [str(x) for x in d.get("phys3") or []], c
        assert v["cas"] == (d.get("cas") or []), c
        assert v.get("year") == d.get("year") and v.get("grades") == (d.get("grades") or None), c


SERIES_HEADER = """\
# The series Chemistry 3.0 (docs/content-format.md, section 2).
# title, author and license are written by hand. volumes and slugs are generated from roadmap.yaml by
#   uv run --with pyyaml python tools/roadmap_export.py export
# volumes lists the codes in the order of roadmap.yaml; slugs gives the folder slug of each code: content/<code>-<slug>/.
"""
SERIES_DEFAULTS = {"title": "Chemistry 3.0", "author": "Duc-Tam Nguyen", "license": "CC BY-NC-SA 4.0"}


def render_series(vols, cat, current):
    """content/series.yaml: the fields written by hand from the current file, then the volumes and their slugs."""
    old = yaml.safe_load(current) if current else {}
    old = old if isinstance(old, dict) else {}
    codes = sorted(vols, key=order_key(cat))
    out = [SERIES_HEADER]
    for k, v in SERIES_DEFAULTS.items():
        out.append(f"{k}: {scalar(str(old.get(k) or v))}")
    out.append("volumes: " + flow(codes))
    out.append("slugs:")
    for c in codes:
        out.append(f"  {c}: {vols[c]['slug']}")
    text = "\n".join(out) + "\n"
    data = yaml.safe_load(text)
    assert data["volumes"] == codes and all(data["slugs"][c] == vols[c]["slug"] for c in codes)
    return text


def read(path):
    if not os.path.exists(path):
        return ""
    with open(path, encoding="utf-8") as f:
        return f.read()


def summary(vols):
    edges = sum(len(d.get("prereqs") or []) for d in vols.values())
    math3 = sum(len(d.get("math3") or []) for d in vols.values())
    phys3 = sum(len(d.get("phys3") or []) for d in vols.values())
    pages = sum(d.get("pages") or 0 for d in vols.values())
    return f"{len(vols)} volumes, {pages:,} pages, {edges} prerequisite links, {math3} Math 3.0 links, {phys3} Physics 3.0 links"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["export", "check"])
    ap.add_argument("root", nargs="?", default=os.path.join("docs", "plan", "roadmap"))
    ap.add_argument("-o", "--yaml", default="roadmap.yaml", help="the catalogue to write or compare")
    ap.add_argument("--series", default=os.path.join("content", "series.yaml"), help="the series file")
    a = ap.parse_args()
    cat = load_catalogue(a.root)
    vols, errs = parse(a.root)
    missing = fill(vols, cat)
    errs += check(vols, cat)
    if missing:
        print(f"{len(missing)} volumes have only their line of the catalogue, and no plan yet: {', '.join(missing)}")
    for e in errs:
        print(e)
    if errs:
        print(f"{summary(vols)}, {len(errs)} problems")
        return 1
    text = render(vols, cat)
    series_now = read(a.series)
    series = render_series(vols, cat, series_now)
    if a.command == "export":
        with open(a.yaml, "w", encoding="utf-8") as f:
            f.write(text)
        os.makedirs(os.path.dirname(a.series) or ".", exist_ok=True)
        with open(a.series, "w", encoding="utf-8") as f:
            f.write(series)
        print(f"{a.yaml}: {summary(vols)}")
        print(f"{a.series}: {len(vols)} volumes")
        return 0
    if series_now != series:
        print(f"{a.series}: {'not found' if not series_now else 'differs from the catalogue'}; run the export")
        return 1
    print(f"{a.series}: current")
    if os.path.exists(a.yaml):
        with open(a.yaml, encoding="utf-8") as f:
            current = f.read()
        if current != text:
            print(f"{a.yaml}: differs from the catalogue and the shelf files; run the export")
            return 1
        print(f"{a.yaml}: current")
    else:
        print(f"{a.yaml}: not found")
        return 1
    print(f"{summary(vols)}, 0 problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
