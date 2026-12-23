"""Shared by the figures of the front matter of I1: the chapters, what each one leans on, the ways through the book, and the
things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _i1_02 import DOWN, MARK, STRUT, UP, WRONG, page
from chb.figlib import tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "I1-main-group-chemistry"
W = 13.46                                                # the width of a page across the text, in centimetres
BLUE, BROWN, VIOLET = "#1D4ED8", "#B45309", "#86198F"

PARTS = [("The tools", (1, 2, 3, 4)), ("The s block", (5, 6)), ("The p block", (7, 8, 9, 10, 11, 12)), ("Beyond the blocks", (13, 14))]
TITLES = {1: "The Table as a Map", 2: "Why Salts Have Their Formulas", 3: "Redox Maps of an Element", 4: "Hydrogen", 5: "The Alkali Metals",
          6: "The Alkaline Earths", 7: "Boron and Aluminium", 8: "Carbon to Lead", 9: "Nitrogen and Phosphorus", 10: "Oxygen and Sulfur",
          11: "The Halogens", 12: "The Noble Gases", 13: "Mercury and the Inert Pair", 14: "Elements in the World"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)

# docs/plan/volumes/I1.md, Section 3.1. Chapter 14 looks back at all the families, and the caption says so.
USES = {4: (2,), 5: (2,), 6: (2,), 9: (3,), 10: (3,), 11: (2, 3), 12: (2,), 13: (1, 8)}
PATHS = [("all", set(range(1, 15))), ("examination", {1, 2, 3, 6, 7, 8, 9, 11}), ("world", {2, 6, 8, 9, 14})]
LENT = {"world": {3}}                                    # the text of the front matter names the loan
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)

# The home labs of the chapters that wait for their merge. As soon as a chapter is there, its lab block has the word.
COMING = {1: {"paper"}, 5: {"clay", "paper"}, 6: {"egg", "vinegar", "water", "safety-glasses", "pocket-scale"}, 7: {"dry-beans", "paper"},
          9: {"clay", "toothpicks"}, 10: {"paper", "red-cabbage", "sparkling-water", "coffee-filter", "warm-water", "water", "safety-glasses"}}


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block."""
    out, seen = {}, set()
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        n = int(path.parent.name[:2])
        if n == 0 or n == 99:
            continue
        seen.add(n)
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and found:
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(n)
    for n, names in COMING.items():
        for name in names if n not in seen else ():
            out.setdefault(name, set()).add(n)
    return out


__all__ = ["BLUE", "BROWN", "CONTENT", "DOWN", "LENT", "MARK", "PARTS", "PATHS", "STRUT", "TITLES", "UP", "USES", "VIOLET", "W", "WRONG",
           "materials", "page", "tint"]
