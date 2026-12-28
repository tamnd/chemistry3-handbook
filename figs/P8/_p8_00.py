"""Shared by the figures of the front and back matter of P8: the chapters, what each one uses, the ways through the book, and the
things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P8-surface-and-colloid-chemistry"

PARTS = [("Edges", (1, 2, 3, 4)), ("Gas on a solid", (5, 6, 7)), ("Soap", (8, 9)), ("Grains in water", (10, 11, 12, 13))]
TITLES = {1: "Why Are Drops Round?", 2: "Curved Is Different", 3: "Wet or Not Wet", 4: "One Layer Deep", 5: "Seats for Molecules",
          6: "Layers on Layers", 7: "Holes", 8: "Heads and Tails", 9: "Shape from Packing", 10: "Small Things Fall Slowly",
          11: "Friends at a Distance", 12: "Guards, Films and Foams", 13: "Creams and Gels"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 14)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/P8.md, Section 3: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 6: (5,), 7: (2, 3, 6), 8: (4,), 9: (8,), 10: (1,), 11: (10,), 12: (2, 4, 8, 11), 13: (3, 10, 12)}
PATHS = [("all", set(range(1, 14))), ("powders", {1, 2, 3, 5, 6, 7, 13}), ("creams", {1, 2, 3, 4, 8, 9, 10, 11, 12, 13})]
PARTLY = {("powders", 1), ("powders", 2), ("powders", 3), ("powders", 13), ("creams", 3), ("creams", 4), ("creams", 13)}
SKIPS = {("powders", 13, 10), ("powders", 13, 12)}   # only the first half of the milestone, which needs Chapter 6
for _name, _path in PATHS:
    for _n in _path:
        for _u in USES.get(_n, ()):
            assert _u in _path or (_name, _n, _u) in SKIPS, (_name, _n, _u)


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and found:
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(int(path.parent.name[:2]))
    return out


__all__ = ["CONTENT", "PARTLY", "PARTS", "PATHS", "TITLES", "USES", "materials"]
