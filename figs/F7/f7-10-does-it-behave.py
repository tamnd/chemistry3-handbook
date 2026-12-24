"""F7, Chapter 10, fig:cmb-does-it-behave. A turn by 120 degrees with the finished combinations."""

import numpy as np
from _f7_10 import TURN, around, beads, page

from chb.figlib import FULL, figure

A, B = np.array((2, -1, -1)), np.array((0, 1, -1))


@figure("f7-10-does-it-behave", size=(FULL, 2.75), kind="drawing",
        alt="Two lines. In the first line the pattern 1, 1, 1 on a triangle is the same after a turn by 120 degrees. In the second line the pattern 2, minus 1, minus 1 becomes minus 1, 2, minus 1, and this is minus one half of the first pattern of the pair plus three halves of the second one, 0, 1, minus 1.")
def behave(c):
    page(c, FULL, 2.75)
    turned = np.roll(A, 1)
    assert tuple(turned) == (-1, 2, -1) and np.allclose(turned, -0.5 * A + 1.5 * B)
    r = 0.78
    def turn(x, y):
        c.arrow((x - 0.6, y), (x + 0.6, y), color=TURN, width=1.6)
        c.label((x, y + 0.32), "C_3", pos="center", color=TURN)
    y = 5.55
    beads(c, (1.2, y), r, (1, 1, 1))
    turn(3.3, y)
    beads(c, (5.05, y), r, (1, 1, 1))
    c.text((7.0, y), "the same pattern: $\\mathrm{a_1}$", pos="right", gap=0)
    y = 1.85
    beads(c, (1.2, y), r, A)
    turn(3.3, y)
    beads(c, (5.05, y), r, turned)
    c.label((7.05, y), r"= -\tfrac{1}{2}", pos="center")
    beads(c, (8.45, y), r, A)
    c.label((10.35, y), r"+\ \tfrac{3}{2}", pos="center")
    beads(c, (11.65, y), r, B)
    c.text((7.0, y + 1.65), "a mixture of the two members", pos="right", gap=0)
    around(c, (1.2, 5.55), 0.3, 20, 250, kind=TURN)
    around(c, (1.2, 1.85), 0.3, 20, 250, kind=TURN)
