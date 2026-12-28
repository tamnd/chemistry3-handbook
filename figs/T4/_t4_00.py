"""Shared by the figures of the front matter of T4: the chapters, what each one uses, the ways through the book, a plain table and
the things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _t4 import ENERGY, GONE, GREY, LINE, MASS, RIGHT, ROUND, STRUT, diamond, dotted_box, page, says, stream, tint, tonne, unit, words
from _t4_numbers import AMMONIA, NH3, molar

from chb.figlib import FULL, figure

CONTENT = Path(__file__).resolve().parents[2] / "content" / "T4-industrial-chemistry"
PARTS = [("How an industry thinks", (1, 2)), ("Inorganic giants", (3, 4, 5, 6, 7, 8)), ("Organic giants", (9, 10, 11, 12)), ("Shared fences", (13, 14))]
TITLES = {1: "From Coal Tar to Colour", 2: "Feedstocks and the Product Tree", 3: "Hydrogen and Synthesis Gas", 4: "The Haber-Bosch Process",
          5: "Nitric Acid and Fertilizer", 6: "Sulfuric Acid", 7: "Salt, Chlorine and Soda", 8: "Phosphorus, Potash and Titanium White", 9: "Cracking",
          10: "From Alkenes to Everything", 11: "Aromatics, Dyes and Intermediates", 12: "Methanol and Acetic Acid", 13: "Industry as an Ecosystem", 14: "Living Beside a Plant"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/T4.md, Section 3.1: what a chapter uses, and the ways through the volume.
USES = {4: (3,), 5: (4,), 6: (4,), 10: (9,), 12: (3,)}
PATHS = [("all", set(range(1, 15))), ("bread", {2, 3, 4, 5, 8, 13}), ("bottle", {1, 2, 9, 10, 11, 12}), ("fence", {1, 7, 13, 14, 4})]
PARTLY = {("fence", 4)}                  # one section is enough: the loop, 4.5
SKIPS = {("fence", 4, 3), ("bottle", 12, 3)}    # these two ways read 3.2 instead of the whole chapter
for _name, _path in PATHS:
    for _n in _path:
        for _u in USES.get(_n, ()):
            assert _u in _path or (_name, _n, _u) in SKIPS, (_name, _n, _u)


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block, and the set of these chapters."""
    out, labs = {}, set()
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            if "kind=home" not in line:
                continue
            chapter = int(path.parent.name[:2])
            labs.add(chapter)
            found = re.search(r'materials="([^"]*)"', line)
            for part in found[1].split(", ") if found else ():
                out.setdefault(part.split(" ")[0], set()).add(chapter)
    return out, labs


def table(c, xs, y, head, rows, step=0.42, right=13.3, left=0.05):
    """A plain table: the head in grey, a pale band behind each second row, and the left ends of the columns in xs."""
    for x, t in zip(xs, head, strict=True):
        c.text((x, y), STRUT + t, pos="right", color="muted", gap=0)
    for k, row in enumerate(rows):
        yy = y - step * (k + 1.1)
        if k % 2 == 0:
            c.polygon([(left, yy - step / 2), (right, yy - step / 2), (right, yy + step / 2), (left, yy + step / 2)], fill=tint(MASS, 0.92), color=None)
        for x, t in zip(xs, row, strict=True):
            c.text((x, yy), t if t.startswith("$") else STRUT + t, pos="right", gap=0)


__all__ = ["AMMONIA", "ENERGY", "FULL", "GONE", "GREY", "LINE", "MASS", "NH3", "PARTLY", "PARTS", "PATHS", "RIGHT", "ROUND", "STRUT", "TITLES", "USES", "diamond",
           "dotted_box", "figure", "materials", "molar", "page", "says", "stream", "table", "tint", "tonne", "unit", "words"]
