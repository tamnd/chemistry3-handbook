"""P1, Chapter 10, fig:lew-ozone-two-and-one. The two drawings of ozone, and one drawing with the shared part."""

import numpy as np
from _p1_10 import LENGTH, MARK, OZONE, Dots, draw

from chb.figlib import FULL, figure

HALF_ANGLE = np.radians(116.8 / 2)              # CCCBDB
SHAPE = [("O", 0, 0), ("O", np.sin(HALF_ANGLE), np.cos(HALF_ANGLE)), ("O", 2 * np.sin(HALF_ANGLE), 0)]
ONE, TWO = (Dots(SHAPE, d.bonds, d.lone) for d in OZONE)
assert ONE.electrons == TWO.electrons == 18 and ONE.charges == [-1, 1, 0] and TWO.charges == [0, 1, -1]
B = 1.15


@figure("p1-10-ozone-two-and-one", size=(FULL, 1.5), kind="structure",
        alt="Left: ozone with a single bond on the left and a double bond on the right. A two-headed arrow leads to the same "
            "molecule with the double bond on the left. Right: ozone with one full line and one dashed line on each side, both "
            "127.8 picometres, with an angle of 116.8 degrees.")
def two_and_one(c):
    c.fixed = 1.0
    ang = {0: [121, 211, 301, 166], 1: [90, 35], 2: [89, 329]}
    ang2 = {0: [91, 211], 1: [90, 145], 2: [59, 329, 239, 14]}
    draw(c, ONE, (0.4, 0), bond=B, angles=ang)
    draw(c, TWO, (4.2, 0), bond=B, angles=ang2)
    c.arrow((2.95, 0.35), (3.75, 0.35), width=1.3)
    c.arrow((3.75, 0.35), (2.95, 0.35), width=1.3)
    at = draw(c, Dots(SHAPE, {(0, 1): 1, (1, 2): 1}), (9.0, 0), bond=B, signs=False, lone=False)
    m = np.mean(at, axis=0)
    for i, j in ((0, 1), (1, 2)):
        p, q = at[i], at[j]
        u = (q - p) / np.hypot(*(q - p))
        n = np.array([-u[1], u[0]])
        n = n if n @ (m - p) > 0 else -n
        c.segment(p + 0.24 * u + 0.13 * n, q - 0.24 * u + 0.13 * n, width=1.2, dash="dashed", color=MARK)
        c.text((p + q) / 2 - 0.2 * n, str(LENGTH["O3"]), pos="above left" if i == 0 else "above right", gap=2)
    c.label((float(at[1][0]), 0.0), "116.8°", pos="center", size="footnotesize")
    c.text((2.35, -0.75), "two drawings", pos="center", color=MARK)
    c.text((float(at[1][0]), -0.75), "one molecule, lengths in pm", pos="center", color=MARK)
