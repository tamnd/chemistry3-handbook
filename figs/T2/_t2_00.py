"""Shared by the figures of the front and back matter of T2: the chapters, what each one uses, the ways through the book, and the
things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "T2-transport-phenomena-and-unit-operations"

PARTS = [("What crosses, and how fast?", (1, 2, 3, 4, 5)), ("How large must it be?", (6, 7)), ("How do you part what is mixed?", (8, 9, 10, 11, 12))]
TITLES = {1: "Why Stir?", 2: "Viscosity and Momentum", 3: "Conduction and Heat Flux", 4: "Fick's Law",
          5: "Convection and Dimensionless Numbers", 6: "Pipes, Pumps and Packed Beds", 7: "Heat Exchangers", 8: "Equilibrium Stages",
          9: "Distillation", 10: "Absorption and Extraction", 11: "Crystals, Filters and Dryers", 12: "Membranes and Adsorbers"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 13)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/T2.md, Section 3.1: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (2, 5), 7: (3, 5), 9: (8,), 10: (4, 5, 8), 11: (2, 3, 4), 12: (4,)}
PATHS = [("all", set(range(1, 13))), ("columns", {1, 4, 8, 9, 10, 12}), ("nature", {1, 2, 3, 4, 5, 11, 12})]
PARTLY = {("columns", 12), ("nature", 11), ("nature", 12)}   # a part of the chapter is enough: 12.1; 11.4 and 11.5; 12.2 and 12.3
SKIPS = {("columns", 4, 3), ("columns", 10, 5)}              # Chapter 4 says its own law again, and Chapter 10 has a box for Chapter 5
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
