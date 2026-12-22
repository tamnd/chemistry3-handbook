"""P1, Chapter 8, fig:pul-three-kinds-of-radius. Half a distance: in a molecule, in a metal, between neighbours."""

import math

import numpy as np
from _p1_08 import CLOUD, LEFT, METAL

from chb.figlib import FULL, figure, tint

BOND = 198.8                           # pm, the bond of Cl2, NIST WebBook
LOOSE = 175                            # pm, van der Waals radius of chlorine, element page of PubChem
assert round(BOND / 2) == 99 and METAL["Na"] == 186


@figure("p1-08-three-kinds-of-radius", size=(FULL, 2.45), kind="particles",
        alt="Three ways to find a radius, to one scale. Left: two chlorine atoms joined in a molecule, their clouds overlap, "
            "and half the distance of the nuclei is 99 picometres. Middle: two chlorine atoms of different molecules touch "
            "and do not overlap, and half the distance is 175. Right: sodium atoms in a metal touch in rows, and half the "
            "distance is 186.")
def three_kinds(c):
    k = 1 / 135
    rv, rb, rm = LOOSE * k, BOND / 2 * k, METAL["Na"] * k

    def disc(x, y, r):
        c.circle((x, y), r, fill=tint(CLOUD, 0.72), color="muted", width=0.6)

    def half(x0, x1, y, text):
        """The distance of two nuclei, and the first half of it in colour."""
        for x in (x0, x1):
            c.circle((x, y), 0.055, fill="ink", color="none", width=0)
        c.segment((x0, y), ((x0 + x1) / 2, y), color=LEFT, width=2.0)
        c.segment(((x0 + x1) / 2, y), (x1, y), color="muted", width=0.7)
        c.label(((3 * x0 + x1) / 4, y), text, pos="above", color=LEFT, gap=3)

    # (a) the molecule: the outline of the two clouds together
    y, a = 0, math.degrees(math.acos(rb / rv))
    pts = [(rb + rv * math.cos(t), rv * math.sin(t)) for t in np.radians(np.linspace(a - 180, 180 - a, 90))]
    c.polygon([*pts, *((-px, -py) for px, py in pts)], fill=tint(CLOUD, 0.72), color="muted", width=0.6)
    half(-rb, rb, y, "99")
    # (b) two molecules side by side
    x = 5.6
    for s in (-1, 1):
        disc(x + s * rv, y, rv)
    half(x - rv, x + rv, y, "175")
    # (c) the metal
    x = 11.6
    for s in (-1, 1):
        disc(x + s * rm, y, rm)
    half(x - rm, x + rm, y, "186")
    for px, words, name in ((0.0, "in one molecule", "covalent radius of Cl"), (5.6, "side by side", "van der Waals radius of Cl"),
                            (11.6, "in a metal", "metallic radius of Na")):
        c.text((px, -1.95), words)
        c.text((px, -2.55), name, color=LEFT)
