"""Shared by the figures of the front matter of P4: the chapters, what each one uses, the ways through the book, and the things
of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _p4 import FORMED, FORWARD, GREY, HIDDEN, STRUT, USED, page, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P4-chemical-kinetics"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("From numbers to a law", (1, 2, 3)), ("From a law to the steps", (4, 5, 6)), ("The size of a rate constant", (7, 8, 9)),
         ("Chains, helpers and crowds", (10, 11, 12)), ("Fast and strange", (13, 14, 15))]
TITLES = {1: "What Is a Rate?", 2: "The Shape of a Fading Line", 3: "Honest Fits", 4: "One Step or Many?", 5: "Why Warm Is Fast",
          6: "The Ingredient That You Never See", 7: "Counting Collisions", 8: "Over the Pass", 9: "A Molecule Alone", 10: "Chains", 11: "Helpers",
          12: "In a Crowd", 13: "Faster Than Mixing", 14: "Back and Forth", 15: "The Clock Again"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 16)) == sorted(TITLES)

# docs/plan/volumes/P4.md, Section 3.1: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 4: (2,), 5: (2,), 6: (4,), 7: (5,), 8: (7,), 9: (6, 8), 10: (6,), 11: (6,), 12: (8,), 13: (12,), 14: (10,), 15: (3, 6)}
PATHS = [("all", set(range(1, 16))), ("desk", {1, 2, 3, 5, 6, 11, 15}), ("gas", {1, 2, 4, 5, 6, 7, 9, 10, 14})]
LENT = {"desk": {4}, "gas": {8}}                                                # the text of the front matter names them
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)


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


__all__ = ["CONTENT", "FORMED", "FORWARD", "GREY", "HIDDEN", "LENT", "PARTS", "PATHS", "STRUT", "TITLES", "USED", "USES", "W", "materials", "page", "tint"]
