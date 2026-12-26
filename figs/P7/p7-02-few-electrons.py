"""P7, Chapter 2, fig:sit-few-electrons. Twenty-eight atoms of the surface of copper and one extra electron."""

import math

from _p7 import COPPER, STRUT, electron, page, tint
from _p7_numbers import E_CHARGE

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
W = 0.8 * FULL
A = 3.615e-8                                      # cm, the edge of the cube of copper
ATOMS = 4 / (math.sqrt(3) * A * A)                # atoms on 1 cm^2 of the densest face
EXTRA = 20e-6 * 0.5 / E_CHARGE
assert round(ATOMS / 1e15, 2) == 1.77 and round(ATOMS / EXTRA) == 28


@figure("p7-02-few-electrons", size=(W, 2.1), kind="particles",
        alt="Four rows of seven copper atoms, seen from above and close together, with one extra electron on one of them.")
def atoms(c):
    page(c, W, 2.1)
    r = 0.56
    x0, y0 = 0.8, 0.85
    for row in range(4):
        for k in range(7):
            c.circle((x0 + 2 * r * k + r * (row % 2), y0 + math.sqrt(3) * r * row), r, width=0.5, fill=tint(COPPER, 0.35), layer=BACK)
    p = (x0 + 2 * r * 3, y0 + math.sqrt(3) * r * 2)
    electron(c, *p, 0.17)
    c.arrow((9.15, 4.15), (p[0] + 0.25, p[1] + 0.08), width=0.8)
    c.text((10.7, 4.75), STRUT + "one extra", pos="left", gap=0)
    c.text((10.7, 4.32), STRUT + "electron", pos="left", gap=0)
    c.text((8.6, 1.4), STRUT + "28 atoms", pos="right", gap=0)
