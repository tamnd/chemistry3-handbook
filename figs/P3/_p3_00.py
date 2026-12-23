"""Shared by the figures of the front matter of P3: the chapters, what each one uses, the ways through the book, and the
things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P3-chemical-thermodynamics"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("I  The account book", (1, 2, 3)), ("II  Which way?", (4, 5, 6, 7)), ("III  Real substances", (8, 9, 10, 11)),
         ("IV  Reactions", (12, 13, 14))]
TITLES = {1: "What Does a Thermometer Tell You?", 2: "Where Did the Energy Go?", 3: "The Heat Tables", 4: "The One-Way Street",
          5: "Down to Zero", 6: "Two Energies for Chemists", 7: "What Pushes Matter?", 8: "Gases That Do Not Behave",
          9: "Ice, Water, Steam", 10: "The Mixing Problem", 11: "Salt on the Road", 12: "The Balance Point",
          13: "Heat It or Squeeze It?", 14: "One Reaction Pulls Another"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _p in CONTENT.glob("[01][0-9]-*/index.md"):
    _n = int(_p.parent.name[:2])
    _t = re.search(r"^title: (.*)$", _p.read_text(encoding="utf-8"), re.MULTILINE)[1].strip('"')
    assert _n == 0 or _t == TITLES[_n], (_n, _t)

# docs/plan/volumes/P3.md, Section 3.1: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (6,), 8: (7,), 9: (7,), 10: (9,), 11: (10,), 12: (7,), 13: (8, 12), 14: (13,)}
PATHS = [("all", set(range(1, 15))), ("how far", {1, 2, 3, 4, 6, 7, 12, 13}), ("water and life", {1, 2, 4, 6, 7, 9, 10, 11, 12, 14})]
LENT = {"how far": {5, 8}, "water and life": {3, 5, 13}}      # the text of the front matter names them
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)


def materials():
    """{name: set of chapters} of the home and paper labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        n = int(path.parent.name[:2])
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if ("kind=home" in line or "kind=activity" in line) and found:
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(n)
    return out


__all__ = ["CONTENT", "LENT", "PARTS", "PATHS", "TITLES", "USES", "W", "materials"]
