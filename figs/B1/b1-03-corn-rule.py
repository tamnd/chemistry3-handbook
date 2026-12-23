"""B1, Chapter 3, fig:ami-corn. The CORN rule: the H towards the eye, then CO, R, N round the clock."""

import math

from _b1 import STRUT, page
from _b1_03 import _go, bond, hand, write

from chb.figlib import WIDE, figure


@figure("b1-03-corn-rule", size=(WIDE, 1.85), kind="structure",
        alt="Two drawings with a white ball H in the middle, which hides the carbon atom. At the left CO is at the top, R at the lower right "
            "and N at the lower left, and a round arrow goes clockwise from CO over R to N: L. At the right R and N have changed places and "
            "the arrow goes the other way: D.")
def draw(c):
    page(c, WIDE, 1.85)
    for x, places, name in ((2.75, (90, -30, 210), "L"), (8.05, (90, 210, -30), "D")):
        groups = [(places[0], "COO-", -0.4), (places[1], "R", -0.4), (places[2], "NH3+", -0.4), (0, "H", 0)]
        groups[3] = (45, "H", 6)                           # the H stands in front of the paper
        assert hand(groups) == name
        y = 2.35
        for angle, word in zip(places, ("COO-", "R", "NH3+")):
            q = _go((x, y), angle, 1.15)
            bond(c, (x, y), q, 1, (0.25, 0.2), "ink", 1.3)
            write(c, q, word, math.cos(math.radians(angle)) < -0.3, "ink")
        c.circle((x, y), 0.28, n=48, fill="white", color="ink", width=1.2)
        c.label((x, y), r"\mathrm{H}", pos="center")
        s = -1 if name == "L" else 1
        a0 = 90 + s * 28
        c.path([_go((x, y), a0 + s * t * 184 / 40, 0.72) for t in range(41)], color="accent", width=1.8, arrow="->")
        c.text((x, 0.42), STRUT + ("clockwise: L" if name == "L" else "the other way: D"))
