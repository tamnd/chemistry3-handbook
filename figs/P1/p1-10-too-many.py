"""P1, Chapter 10, fig:lew-too-many. SF6 with twelve electrons round sulfur, and with eight and charges."""

import numpy as np
from _p1_10 import BAD, Dots, draw

from chb.figlib import FULL, figure

A = [90, 30, -30, -90, -150, 150]
ATOMS = [("S", 0, 0)] + [("F", np.cos(np.radians(t)), np.sin(np.radians(t))) for t in A]
TWELVE = Dots(ATOMS, {(0, k): 1 for k in range(1, 7)}, [0] + [6] * 6)
IONS = (3, 6)                                     # two opposite fluorine atoms with no line
EIGHT = Dots(ATOMS, {(0, k): 1 for k in range(1, 7) if k not in IONS}, [0] + [8 if k in IONS else 6 for k in range(1, 7)])
assert TWELVE.electrons == EIGHT.electrons == 48 and TWELVE.around(0) == 12 and not any(TWELVE.charges)
assert EIGHT.full and EIGHT.charges == [2, 0, 0, -1, 0, 0, -1]


@figure("p1-10-too-many", size=(FULL, 2.6), kind="structure",
        alt="Two drawings of sulfur hexafluoride. Left: six single bonds, so sulfur counts twelve, and no charges. Right: four single "
            "bonds and two fluoride ions with no line, so sulfur counts eight and has the charge two plus, and the two ions have "
            "one minus each.")
def many(c):
    c.fixed = 1.0
    ang = {k: [A[k - 1], A[k - 1] + 90, A[k - 1] - 90] for k in range(1, 7)}
    ang2 = dict(ang)
    for k in IONS:
        ang2[k] = [A[k - 1], A[k - 1] + 90, A[k - 1] - 90, A[k - 1] + 180, A[k - 1] + 45]
    ang2[0] = [-30]
    draw(c, TWELVE, (2.6, 0), bond=1.05, bad=(0,), angles=ang)
    draw(c, EIGHT, (9.0, 0), bond=1.05, angles=ang2)
    c.text((2.6, -1.85), "S counts 12, no charges", pos="center", color=BAD)
    c.text((9.0, -1.85), "S counts 8, charges 2+ and two minus", pos="center")
