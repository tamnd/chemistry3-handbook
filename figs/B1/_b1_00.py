"""Shared by the figures of the front matter of B1: the chapters, what each one uses, the ways through the book, and the things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "B1-biochemistry"
W = 13.46                                # the width of a page across the text, in centimetres
BLUE, OCHRE, RED, GREEN = "#1D4ED8", "#B45309", "#BE123C", "#0F6868"

PARTS = [("Water and small parts", (1, 2, 3)), ("Proteins", (4, 5, 6)), ("Enzymes", (7, 8, 9)), ("Sugars, fats, genes", (10, 11, 12, 13, 14))]
TITLES = {1: "The Cell as a Chemist Sees It", 2: "Water, Weak Bonds and pH", 3: "Amino Acids", 4: "The Peptide Chain", 5: "Folding", 6: "Haemoglobin",
          7: "What an Enzyme Does", 8: "Michaelis-Menten Kinetics", 9: "Inhibitors", 10: "Carbohydrates", 11: "Lipids and Membranes", 12: "Nucleic Acids",
          13: "Finding and Weighing", 14: "The Paths of Energy"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)

# docs/plan/volumes/B1.md, Section 3.1: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (5,), 8: (7,), 9: (8,), 10: (2,), 11: (2,), 12: (2,), 13: (5,), 14: (9,)}
PATHS = [("all", set(range(1, 15))), ("food", {1, 2, 3, 5, 7, 10, 11}), ("clinic", {2, 3, 6, 7, 8, 9, 11, 14})]
LENT = {"food": {4}, "clinic": {1, 5}}                                     # the front matter says: read the summary of Chapter 4 or 5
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
    if not list(CONTENT.glob("14-*")):                    # until Chapter 14 is on main
        for name in ("water", "yeast", "sugar", "warm-water", "thermometer", "safety-glasses", "paper"):
            out.setdefault(name, set()).add(14)
    return out


__all__ = ["BLUE", "CONTENT", "GREEN", "OCHRE", "PARTS", "PATHS", "RED", "TITLES", "USES", "W", "materials"]
