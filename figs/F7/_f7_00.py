"""Shared by the figures of the front matter of F7: the chapters, what each one uses, the ways through the book, and the things of the
home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _f7 import IMPROPER, INVERSION, MIRROR, STRUT, TURN, page

from chb.figlib import tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "F7-symmetry-and-group-theory-in-chemistry"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("Seeing symmetry", (1, 2, 3)), ("The algebra", (4, 5, 6, 7)), ("Vibrations", (8, 9)), ("Electrons", (10, 11, 12)), ("More symmetry", (13, 14))]
TITLES = {1: "The Moves That Change Nothing", 2: "Point Groups", 3: "What Symmetry Forbids at Once", 4: "Multiplication Tables", 5: "Moves as Matrices",
          6: "The Character Table", 7: "Taking Apart", 8: "Counting Wiggles", 9: "Which Ones Light Can See", 10: "Combining Orbitals", 11: "Octahedra",
          12: "Symmetry That Breaks", 13: "Crystals", 14: "Fluxional Molecules"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():                                              # a chapter that is there has this title
    for _found in CONTENT.glob(f"{_n:02d}-*/chapter.yaml"):
        assert re.search(rf'^title: "?{re.escape(_title)}"?$', _found.read_text(encoding="utf-8"), re.MULTILINE), _title

# docs/plan/volumes/F7.md: what a chapter uses, and the four ways through the volume. Only the nearest chapters stand here.
USES = {2: (1,), 3: (2,), 4: (2,), 5: (4,), 6: (5,), 7: (6,), 8: (7,), 9: (8,), 10: (7,), 11: (10,), 12: (11,), 13: (2, 5), 14: (4, 9)}
PATHS = [("whole", set(range(1, 15))), ("bands", set(range(1, 10))), ("orbitals", {1, 2, 4, 5, 6, 7, 9, 10, 11, 12}), ("crystals", {1, 2, 3, 5, 13})]
HALF = {("orbitals", 9)}                                                       # only the first section
LENT = {"orbitals": {8}, "crystals": {4}}                                      # left out by this way; the front matter says so
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)


def materials():
    """{name: {chapter: amount}} of the home labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and found and found[1]:
                for part in found[1].split(", "):
                    name, _, much = part.partition(" ")
                    out.setdefault(name, {})[int(path.parent.name[:2])] = much
    return out


__all__ = ["CONTENT", "HALF", "IMPROPER", "INVERSION", "LENT", "MIRROR", "PARTS", "PATHS", "STRUT", "TITLES", "TURN", "USES", "W", "materials", "page", "tint"]
