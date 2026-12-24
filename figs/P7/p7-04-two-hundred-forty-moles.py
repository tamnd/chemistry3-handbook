"""P7, Chapter 4, fig:lay-two-hundred-forty-moles. What the law asks for at 200 mV, and what has room."""

import random

from _p7 import ANION, STRUT, WATER, page, tint
from _p7_04 import metal, wet_ion
from _p7_numbers import N_A

from chb.figlib import FULL, figure

EDGE, WIDE, CM = 2.4, 0.8, 1.72                                             # nm, nm, and cm for one nm
assert round(240e3 * N_A * (EDGE * 1e-9)**3, -2) == 2000 and round(EDGE / WIDE)**3 == 27
rng = random.Random(4)
DOTS = [(rng.random(), rng.random()) for _ in range(200)]                   # one in ten


@figure("p7-04-two-hundred-forty-moles", size=(FULL, 2.3), kind="particles",
        alt="Two squares at a metal wall, each with an edge of 2.4 nanometres. The left one is full of 200 small dots without any order. The right one has nine "
            "large discs in three rows of three, each a minus ion with its water, 0.8 nanometres wide.")
def cubes(c):
    page(c, FULL, 2.3)
    side = EDGE * CM
    for x0, words in ((1.0, "2000 points (one in ten, simulated)"), (7.7, "27 ions with their water")):
        c.path([(x0, 1.05), (x0 + side, 1.05), (x0 + side, 1.05 + side), (x0, 1.05 + side)], closed=True, width=0.8, fill=tint(WATER, 0.88))
        metal(c, x0 - 0.6, 1.05, x0, 1.05 + side)
        c.text((x0 + side / 2, 0.45), STRUT + words)
    for u, v in DOTS:
        c.circle((1.0 + 0.05 + u * (side - 0.1), 1.1 + v * (side - 0.1)), 0.045, color=None, fill=ANION)
    for j in range(3):
        for k in range(3):
            wet_ion(c, 7.7 + (j + 0.5) * WIDE * CM, 1.05 + (k + 0.5) * WIDE * CM, -1, r=0.2 * CM, coat=0.4 * CM - 0.01)
    c.segment((11.95, 1.05), (11.95, 1.05 + WIDE * CM), width=0.9, arrow="<->")
    c.label((12.0, 1.05 + WIDE * CM / 2), r"0.8\ \mathrm{nm}", pos="right")
    c.segment((5.28, 1.05), (5.28, 1.05 + side), width=0.9, arrow="<->")
    c.label((5.33, 1.05 + side / 2), r"2.4\ \mathrm{nm}", pos="right")
