"""O2, Chapter 1, fig:mov-crowd. Methanal, ethanal and acetone from above, with the van der Waals radii of their atoms."""

import math

import numpy as np
from _o2 import cross, page, tint
from _o2_01 import ink, say

from chb.figlib import FULL, figure

H = 2.35
SCALE = 0.62
RADIUS = {"H": 1.10, "C": 1.70, "O": 1.52}
LIGHT = {"H": "#FFFFFF", "C": "#D5D9DF", "O": "#F3B9BC"}


def at(deg, r, z=0.0):
    a = math.radians(deg)
    return np.array([r * math.cos(a), r * math.sin(a), z])


def methyl(deg):
    """A methyl group at 1.51 angstroms in the direction deg from the carbon atom of C=O, with one H atom in the plane on the side of O."""
    axis = at(deg, 1.0)
    side = at(deg - 90 if deg > 180 and deg < 270 else deg + 90, 1.0)
    mid = 1.51 * axis
    out = [("C", mid)]
    for turn in (0, 120, 240):
        t = math.radians(turn)
        out.append(("H", mid + 1.09 * (axis / 3 + 0.943 * (math.cos(t) * side + math.sin(t) * np.array([0, 0, 1.0])))))
    return out


THREE = (("methanal", [("H", at(212, 1.11)), ("H", at(328, 1.11))]), ("ethanal", [*methyl(214), ("H", at(328, 1.11))]), ("acetone", [*methyl(212), *methyl(328)]))


@figure("o2-01-crowd-at-the-carbon", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three molecules from above as balls that touch, to one scale. A cross marks the carbon atom of C=O. In methanal two small H atoms stand beside it. In ethanal one of them is a CH3 group, and one of its H atoms stands up beside the cross. "
            "In acetone there are two CH3 groups, and an H atom stands up on each side of the cross.")
def crowd(c):
    page(c, FULL, H)
    for x, (name, more) in zip((2.0, 6.35, 11.05), THREE, strict=True):
        o = np.array((x, 3.1))
        atoms = [("C", np.zeros(3)), ("O", at(90, 1.21)), *more]
        for symbol, p in sorted(atoms, key=lambda a: a[1][2] + 0.02 * (a[0] == "H")):
            c.circle(o + SCALE * p[:2], SCALE * RADIUS[symbol], color="ink", width=0.7, fill=LIGHT[symbol])
        for symbol, p in atoms:
            if p[2] > -0.1 and symbol != "C":
                c.label(o + SCALE * p[:2] * 1.12, f"\\mathrm{{{symbol}}}", pos="center", color=ink(symbol) if symbol == "O" else "ink")
        cross(c, *o, 0.13, colour="#1F2328")
        say(c, x, 0.3, name)
