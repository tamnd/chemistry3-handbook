"""M1, Chapter 11, fig:tac-turning. One corner of the chain seen along a bond, turned by 120 degrees twice: the order of the three groups does not change. In the other hand the order runs the other way."""

import math

from _m1_11 import DOWN, GREY, UP, page, tint, words
from chb.figlib import FULL, figure





@figure("m1-11-turning-does-not-help", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two rows of wheels. In the upper row the wheel has chain, CH3 and H clockwise, and it is shown in three turned places. In the lower row the order is anticlockwise in all three places.")
def turning_does_not_help(c):
    page(c, FULL, 3.0)
    for y, way, colour, title in ((5.55, -1, UP, "one hand"), (2.05, 1, DOWN, "the other hand")):
        words(c, 0.2, y + 0.25, title, pos="right", colour=colour)
        words(c, 0.2, y - 0.25, "clockwise: " + ("chain, CH$_3$, H" if way < 0 else "chain, H, CH$_3$"), pos="right")
        for j in range(3):
            x, r = 6.3 + 2.9 * j, 0.62
            for k, name in enumerate(("chain", "CH$_3$", "H")):
                a = 90 - 120 * j * 0.5 * 2 / 3 + way * 120 * k
                u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
                c.segment((x, y), (x + 1.0 * u, y + 1.0 * v), color="ink", width=1.4)
                words(c, x + (1.1 if abs(u) > 0.4 else 1.3) * u, y + (1.25 if abs(u) < 0.95 else 1.1) * v, name, colour=colour if k == 1 else "ink", pos="right" if u > 0.4 else "left" if u < -0.4 else "center", gap=2)
            c.circle((x, y), 0.3, fill=tint(colour, 0.7), color=colour, width=1.2)
            if j < 2:
                c.arrow((x + 1.3, y - 0.9), (x + 1.75, y - 0.9), color=GREY)
    c.segment((0.2, 3.8), (13.3, 3.8), color="light", width=0.8)
