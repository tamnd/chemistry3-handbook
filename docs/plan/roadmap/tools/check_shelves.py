"""Check the shelf files against the master catalogue.
Run: python3 tools/check_shelves.py [S P ...]   (no argument: every shelf file that exists)
Faults: a volume missing, out of order or with a YAML block that differs from 'catalogue.py yaml'; a missing part;
too few chapters, figures or simulations for the level; an unknown code; a dash, an ellipsis or a banned word;
a paragraph broken over lines; a volume plan under the word minimum of its level."""
import os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..")
sys.path.insert(0, here); import catalogue as C
vols = C.load(); by = {v["code"]: v for v in vols}
SCHOOL = ("elementary", "middle", "high"); UNI = ("undergraduate", "graduate", "research")
PARTS = ["Why read it", "Milestone", "Chapters", "Figures", "Experiments", "Simulations", "Misconceptions", "Recent research", "Sources", "Lean", "Links"]
NOT = {"Recent research": ("elementary", "middle", "high", "undergraduate"), "Misconceptions": ("research",)}
MINWORDS = {"elementary": 450, "middle": 500, "high": 550, "undergraduate": 600, "graduate": 600, "research": 600}
MINCH = {"elementary": 8, "middle": 8, "high": 8, "undergraduate": 8, "graduate": 8, "research": 8}
MINFIG = {l: 8 for l in C.LEVELS}
BANNED = r"beautiful|elegant|powerful|remarkable|striking|stunning|profound|magical|amazing|crucial|vital|pivotal|seamless|clearly|obviously|trivially|simply|of course|delve|deep dive|unpack|leverage|harness|landscape|realm|tapestry|embark|foster|underscore|showcase|intricate|nuanced|multifaceted|holistic|synergy|testament|basically|essentially|actually|really|very|quite|currently|recently|nowadays|revolutionary|mind-blowing|cutting-edge|game-changing|groundbreaking"
def yaml_of(v):
    s = [f"code: {v['code']}", f"title: {C.q(v['title'])}", f"slug: {C.slug(v['title'])}", f"shelf: {v['code'][0]}", f"level: {v['level']}"]
    if "year" in v: s.append(f"year: {v['year']}")
    if "grades" in v: s.append(f"grades: {v['grades']}")
    s += [f"prereqs: [{', '.join(v['prereqs'])}]", f"math3: [{', '.join(v['math3'])}]", f"phys3: [{', '.join(v['phys3'])}]", f"cas: {v['cas']}", f"pages: {v['pages']}", "status: planned"]
    if v["level"] in ("graduate", "research"): s.append("state: 2026-12")
    return "\n".join(s)
def check(sh):
    f = os.path.join(root, C.FILES[sh]); errs = []
    if not os.path.exists(f): return [f"{C.FILES[sh]}: missing"]
    t = open(f).read()
    heads = re.findall(r"^### ([A-Z]\d+) (.+)$", t, re.M); want = [(v["code"], v["title"]) for v in vols if v["code"][0] == sh]
    for w in want:
        if w not in heads: errs.append(f"{w[0]}: no heading '### {w[0]} {w[1]}'")
    if [h for h in heads if h in want] != want: errs.append("volumes out of order or missing")
    if not re.search(r"^## Summary", t, re.M): errs.append("no '## Summary' table")
    if not re.search(r"^## .*[Cc]oncept homes", t, re.M): errs.append("no '## Concept homes' section")
    if not re.search(r"^## Proposed changes", t, re.M): errs.append("no '## Proposed changes' section")
    for c, title in want:
        v = by[c]; m = re.search(rf"^### {c} .*?(?=^### |^## |\Z)", t, re.M | re.S)
        if not m: continue
        b = m.group(0); y = re.search(r"```yaml\n(.*?)\n```", b, re.S)
        if not y: errs.append(f"{c}: no yaml block")
        elif y.group(1).strip() != yaml_of(v): errs.append(f"{c}: yaml differs from 'catalogue.py yaml {sh}'")
        part = {}
        for p in re.finditer(r"^\*\*([^*\n]+?)\.\*\* (.*)$", b, re.M): part[p.group(1)] = p.group(2)
        for p in PARTS:
            if v["level"] in NOT.get(p, ()): continue
            if p not in part: errs.append(f"{c}: no part **{p}.**")
        ch = [int(n) for n in re.findall(r"(?:^|[.;?!)] )(\d{1,2}) (?=[A-Z\"$(])", part.get("Chapters", ""))]
        n = 0
        for k in ch:
            if k == n + 1: n = k
        if n < MINCH[v["level"]]: errs.append(f"{c}: {n} chapters found, at least {MINCH[v['level']]} (write '1 Title: ...; 2 Title: ...')")
        nf = len(re.findall(r"\(\d+\) ", part.get("Figures", "")))
        if nf < MINFIG[v["level"]]: errs.append(f"{c}: {nf} figures found, at least {MINFIG[v['level']]} (write '(1) ...; (2) ...')")
        ns = len(re.findall(r"`[a-z][a-z0-9-]*`", part.get("Simulations", "")))
        if ns < (1 if v["level"] in ("elementary", "middle") else 3): errs.append(f"{c}: {ns} named simulations, too few")
        w = len(re.sub(r"```.*?```", "", b, flags=re.S).split())
        if w < MINWORDS[v["level"]]: errs.append(f"{c}: {w} words, at least {MINWORDS[v['level']]}")
        for k in re.findall(r"(?<![\w:/.])([A-Z]\d{1,2})(?![\w°-])", part.get("Links", "")):
            if k[0] in C.SHELVES and k not in by: errs.append(f"{c}: Links names unknown volume {k}")
    code = False
    for i, l in enumerate(t.split("\n"), 1):
        if l.startswith("```"): code = not code
        if re.search("[\u2013\u2014\u2026]", l): errs.append(f"line {i}: dash or ellipsis character")
        if code: continue
        q = re.sub(r'"[^"]*"|\*[^*\n]+\*|`[^`]*`|\([^()]*https?:[^()]*\)', "", l)
        for m in re.finditer(rf"\b(?:{BANNED})\b", q, re.I): errs.append(f"line {i}: banned word '{m.group(0)}'")
    ls = t.split("\n")
    for i in range(1, len(ls)):
        if ls[i] and ls[i - 1] and re.match(r"[a-z(]", ls[i]) and not ls[i - 1].startswith(("|", "-", "#", "`", "code", "title")) and ":" not in ls[i][:12]: errs.append(f"line {i+1}: a paragraph is broken over lines")
    return errs
if __name__ == "__main__":
    todo = sys.argv[1:] or [s for s in C.SHELVES if os.path.exists(os.path.join(root, C.FILES[s]))]; bad = 0
    for sh in todo:
        e = check(sh); bad += len(e); print(f"{C.FILES[sh]}: " + ("ok" if not e else f"{len(e)} faults")); [print("  " + x) for x in e[:60]]
    sys.exit(1 if bad else 0)
