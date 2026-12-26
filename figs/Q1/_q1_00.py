"""Shared by the figures of the front matter of Q1: the chapters, what each one uses, the ways through the book, and the things
of the labs that a reader does by hand.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, STRUT, TOTAL, page, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "Q1-quantum-chemistry"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("One particle", (1, 2, 3, 4, 5)), ("From one electron to many", (6, 7, 8, 9)), ("The bond", (10, 11, 12, 13, 14))]
TITLES = {1: "Why Atoms Do Not Collapse", 2: "Waves in Boxes", 3: "States and Operators", 4: "Molecules that Vibrate and Turn", 5: "The Hydrogen Atom",
          6: "Spin and Pauli", 7: "The Variational Principle", 8: "Helium", 9: "Small Disturbances", 10: "The Hydrogen Molecule Ion",
          11: "Two Pictures of H₂", 12: "Hückel Theory", 13: "The Hartree-Fock Method", 14: "What Is Missing"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    assert f"title: {_title}\n" in next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8"), _title

# docs/plan/volumes/Q1.md, Section 3.1: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 7: (5,), 8: (5, 6, 7), 9: (3, 5, 7), 10: (5, 7), 11: (6, 10), 12: (2, 7), 13: (6, 7, 8, 11), 14: (8, 11, 13)}
PATHS = [("all", set(range(1, 15))), ("bond", {1, 2, 3, 4, 5, 6, 7, 10, 11, 12}), ("program", set(range(1, 15)) - {9, 12}), ("light", {1, 2, 3, 4, 5, 6, 7, 9})]
PARTLY = {("bond", 4), ("program", 4)}   # Sections 4.2 and 4.4 are enough on these ways
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) <= _path, (_name, _n)


def materials(kinds=("home", "activity")):
    """{name: set of chapters} of the labs that a reader does by hand, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if any(f"kind={k}" in line for k in kinds) and found:
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(int(path.parent.name[:2]))
    return out


__all__ = ["CONTENT", "GREY", "KINETIC", "MINUS", "PARTLY", "PARTS", "PATHS", "PLUS", "POTENTIAL", "SQUARE", "STRUT", "TITLES", "TOTAL", "USES", "W",
           "materials", "page", "tint"]
