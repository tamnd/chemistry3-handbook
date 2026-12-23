"""Shared by the figures of the front matter of A1: the chapters, what each one uses, the ways through the book, the verbs, and
the things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _a1 import ANALYTE, GREY, INDICATOR, PRODUCT, RIGHT, STRUT, TITRANT, VERBS, WRONG, cross, hook, page, strip, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "A1-quantitative-analysis"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("A number that you can trust", (1, 2, 3)), ("Equilibrium goes to work", (4, 5, 6, 7, 8, 9)), ("Instruments", (10, 11, 12)), ("The whole analysis", (13, 14))]
TITLES = {1: "The Question before the Balance", 2: "From the Sample to the Clear Solution", 3: "Standards", 4: "Speciation", 5: "Acid-Base Titration", 6: "Activity",
          7: "Complexes and Hard Water", 8: "Redox Titration", 9: "Precipitates and Gravimetry", 10: "Colour and Concentration", 11: "Calibration",
          12: "Electrodes in Use", 13: "The Uncertainty Budget", 14: "Quality"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)

# docs/plan/volumes/A1.md, Section 3.1: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 5: (4,), 6: (4,), 7: (5,), 8: (3,), 9: (3,), 10: (3,), 11: (3,), 12: (3,), 13: (11,), 14: (13,)}
PATHS = [("all", set(range(1, 15))), ("judge", {1, 2, 3, 11, 13, 14}), ("burette", {3, 4, 5, 7, 8, 9, 13})]
LENT = {"judge": set(), "burette": {2, 11}}                                     # the text of the front matter names them
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)

# The home of each chapter on the strip of the seven verbs, as the table of Chapter 1 has it.
HOME = {"ask": (1,), "sample": (1,), "prepare": (2,), "separate": (2, 9), "measure": (5, 7, 8, 9, 10, 12), "compare": (3, 4, 6, 11), "tell": (13, 14)}
assert tuple(HOME) == VERBS and {n for v in HOME.values() for n in v} == set(TITLES)

# The home labs of the chapters that wait for their merge. As soon as a chapter is there, its lab block has the word.
COMING = {9: {"water", "paper", "pocket-scale", "safety-glasses"}, 10: {"tea-bag", "warm-water", "water", "food-colour", "paper", "pocket-scale", "safety-glasses"},
          14: {"water", "coin", "paper", "pocket-scale"}}


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block."""
    out, seen = {}, set()
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        n = int(path.parent.name[:2])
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


__all__ = ["ANALYTE", "CONTENT", "GREY", "HOME", "INDICATOR", "LENT", "PARTS", "PATHS", "PRODUCT", "RIGHT", "STRUT", "TITLES", "TITRANT", "USES", "VERBS", "W", "WRONG",
           "cross", "hook", "materials", "page", "strip", "tint"]
