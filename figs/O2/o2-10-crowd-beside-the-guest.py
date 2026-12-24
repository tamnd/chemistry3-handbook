"""O2, Chapter 10, fig:dir-crowd. Toluene and tert-butylbenzene with the true sizes of their atoms, seen from above the ring.

The places are computed from usual bond lengths (ring 1.397, C-C 1.51 and 1.53, C-H 1.09 angstroms) and tetrahedral angles. The radii are 1.70 for C and 1.20 for H."""

import math

import numpy as np
from _o2 import page
from _o2_10 import GREY, IN, say, tint

from chb.figlib import FULL, elements, figure

H = 2.75
SIZE = {"C": 1.70, "H": 1.20}
CM_PER_A = 0.62


def three(top, axis, first, length, along, turn):
    """Three atoms round an axis from the atom top. first is the direction, at a right angle to the axis, of the first of them."""
    side = np.cross(axis, first)
    out = []
    for k in range(3):
        a = math.radians(turn + 120 * k)
        out.append(top + length * (along * axis + math.sqrt(1 - along ** 2) * (math.cos(a) * first + math.sin(a) * side)))
    return out


def atoms(large):
    unit = [np.array([math.sin(math.radians(60 * k)), math.cos(math.radians(60 * k)), 0.0]) for k in range(6)]
    found = [("C", 1.397 * u, "") for u in unit] + [("H", 2.48 * u, "ortho" if k in (1, 5) else "") for k, u in enumerate(unit) if k]
    up, out = np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0])
    top = (1.397 + 1.51) * up
    found.append(("C", top, ""))
    if not large:
        return found + [("H", p, "") for p in three(top, up, out, 1.09, 1 / 3, 90)]
    for p in three(top, up, out, 1.53, 1 / 3, 0):
        found.append(("C", p, ""))
        axis = (p - top) / 1.53
        back = -(up - axis * (up @ axis))
        found += [("H", q, "") for q in three(p, axis, back / np.linalg.norm(back), 1.09, 1 / 3, 60)]
    return found


@figure("o2-10-crowd-beside-the-guest", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two molecules as discs with the true sizes of the atoms, seen from above the ring. In toluene the small CH3 group hardly reaches the blue hydrogen atoms at ortho. In tert-butylbenzene the large group spreads over both of them.")
def crowd(c):
    page(c, FULL, H)
    for x, large, words in ((3.4, False, "toluene"), (10.0, True, r"\textit{tert}-butylbenzene")):
        o = np.array([x, 2.95])
        for symbol, p, mark in sorted(atoms(large), key=lambda a: (round(a[1][2], 2), a[0])):
            colour = elements.colour(symbol)
            c.circle(o + CM_PER_A * p[:2], CM_PER_A * SIZE[symbol], color=IN if mark else "ink", width=1.6 if mark else 0.6, fill=tint(IN, 0.6) if mark else tint(colour, 0.35) if symbol == "C" else colour)
            if mark:
                c.text(o + CM_PER_A * p[:2] * 1.12, r"\textit{o}", color="ink")
        say(c, x, 0.25, words)
    say(c, 6.7, 0.25, "blue: H at \\textit{ortho}", GREY)
