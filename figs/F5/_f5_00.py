"""Shared by the figures of the front and back matter of F5: the chapters, what each one uses, and the ways through the book.

The titles are read from the chapters, so that the map cannot show an old one."""

import re
from pathlib import Path

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "F5-programming-and-data-for-chemists"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("First programs", (1, 2, 3)), ("Numbers from curves", (4, 5, 6, 7)), ("Models in time and at rest", (8, 9, 10)), ("Molecules as data", (11, 12, 13))]
TITLES = {int(p.parent.name[:2]): re.search(r"^title: (.*)$", p.read_text(encoding="utf-8"), re.MULTILINE)[1].strip('"')
          for p in sorted(CONTENT.glob("[0-9][0-9]-*/chapter.yaml")) if int(p.parent.name[:2]) in range(1, 14)}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 14)) == sorted(TITLES), TITLES

# docs/plan/volumes/F5.md: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (6,), 8: (3,), 9: (8,), 10: (3,), 11: (3,), 12: (11,), 13: (5,)}
PATHS = [("all", set(range(1, 14))), ("instrument", {1, 2, 3, 4, 5, 6, 13}), ("model", {1, 2, 3, 5, 8, 9, 10, 13})]
LENT = {"model": {4}}                                                           # the text of the front matter names it
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)

__all__ = ["BAD", "CHOSEN", "CONTENT", "GOOD", "LENT", "LOST", "PARTS", "PATHS", "RAW", "STRUT", "TITLES", "USES", "W", "page", "tint"]
