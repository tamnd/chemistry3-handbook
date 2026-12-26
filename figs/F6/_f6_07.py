"""Shared by the figures of F6, Chapter 7: the page of 1858 as numbers, and bars that are built from bricks.
All places are in centimetres. The atoms and the tables are those of Chapter 6, the old page is that of the volume.

    SHARE["oxygen"]                                 pairs (substance, share) from page 9 of the print
    wall(c, x, y, 0.1, 48, 16, "O")                 a bar of 48 at 0.1 cm for each unit, cut into bricks of 16
    molecule(c, x, y, "HCl", 0.2)                   atoms that touch each other, in the colours of the elements
"""

import csv

from _f6 import page as leaf
from _f6_06 import (
    CREAM, FULL, GREY, INK, METAL, SLIP, SOURCE, STRUT, TODAY, W, WIDE, WOOD, balance, box, card, ch, desk, dot, figure, grid, math, page, rows, say,
    sheet, strip, tidy, tint, today, when,
)

INKS = {"H": "#7B8494", "O": "#DC2626", "N": "#2563EB", "C": "#3B3B3F", "Cl": "#2F8F4E", "P": "#C2570C", "S": "#A88600", "Hg": "#64748B",
        "As": "#7C4D9E", "Br": "#8B2E16", "Fe": "#B45309", "X": "#0B7285"}
NAMES = {"hydrogen": "H", "oxygen": "O", "nitrogen": "N", "carbon": "C", "chlorine": "Cl", "phosphorus": "P", "sulfur": "S", "mercury": "Hg",
         "arsenic": "As", "bromine": "Br", "iron": "Fe"}
AIR = 28.87                                          # a gas with the density 1 against air, on the scale with 2 for hydrogen


def _shares():
    out = {}
    with open("data/F6/sunto-1858/extract/shares-page-9.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["element"], []).append((r["name_today"], float(r["share"])))
    return out


SHARE = _shares()
MOLECULE = {}
with open("data/F6/sunto-1858/extract/molecules-page-9.csv", newline="", encoding="utf-8") as _f:
    MOLECULE = {r["name_today"]: float(r["weight_of_the_molecule"]) for r in csv.DictReader(_f)}


def share(element, name):
    """The share of an element in a substance of page 9."""
    return dict(SHARE[element])[name]


def wall(c, x, y, unit, value, brick, element, h=0.44, k=0.62, empty=False):
    """A bar for one share, with its left end at x and its middle at y. unit is the length of 1 in cm. The bar is cut into bricks; a rest
    that is no whole brick is orange. Gives the right end."""
    ink, whole = INKS[element], int(value / brick + 1e-9)
    for n in range(whole):
        a = x + unit * brick * n
        box(c, a, y - h / 2, a + unit * brick, y + h / 2, "white" if empty else tint(ink, k), ink, 1.1)
    if value - whole * brick > 1e-9:
        box(c, x + unit * brick * whole, y - h / 2, x + unit * value, y + h / 2, tint(SLIP, 0.35), SLIP, 1.1)
    return x + unit * value


SIZE = {"H": 0.7, "O": 1.0, "N": 1.0, "C": 1.05, "Cl": 1.35, "P": 1.3, "S": 1.3, "Hg": 1.5, "As": 1.4}


def atom(c, x, y, name, r, words=True, size="footnotesize"):
    """One atom as a circle in the colour of its element."""
    c.circle((x, y), r, n=40, color=INKS[name], fill=tint(INKS[name], 0.68), width=1.1)
    if words:
        say(c, x, y, name, size=size)


def molecule(c, x, y, names, r=0.2, words=False, size="footnotesize"):
    """Atoms in a row that touch, with the middle of the row at (x, y). r is the radius for the size 1."""
    rs = [r * SIZE[n] for n in names]
    a = x - sum(rs)
    for n, q in zip(names, rs, strict=True):
        atom(c, a + q, y, n, q, words, size)
        a += 2 * q


__all__ = ["AIR", "CREAM", "FULL", "GREY", "INK", "INKS", "METAL", "MOLECULE", "NAMES", "SHARE", "SLIP", "SOURCE", "STRUT", "TODAY", "W", "WIDE",
           "WOOD", "atom", "balance", "box", "card", "ch", "desk", "dot", "figure", "grid", "leaf", "math", "molecule", "page", "rows", "say",
           "share", "sheet", "strip", "tidy", "tint", "today", "wall", "when"]
