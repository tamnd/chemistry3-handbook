"""B1, Chapter 9, fig:inh-summary. Three kinds of brakes: the picture, the curve and the test of each."""

import math

from _b1 import page
from _b1_08 import line, say, small
from _b1_09 import BRAKE, FREE, other, same, seats
from chb.figlib import FULL, figure

HEADS = ("the same seat", "another seat", "a bond that stays")
TESTS = (("much substrate", "pushes it out"), ("much substrate", "does not help"), ("washing", "does not help"))


@figure("b1-09-summary-brakes", size=(FULL, 3.5), kind="graph",
        alt="Three columns. The same seat: a brake in the pocket, two curves of the rate against the substrate that meet far to the right, much substrate pushes it out. Another seat: a brake at the back, the curve ends lower, much substrate does not help. "
            "A bond that stays: a brake fixed in the pocket by a short bar, the rate falls with time, washing does not help.")
def draw(c):
    page(c, FULL, 3.5)
    for k in range(3):
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 0.1, x + 4.25, 8.75, 0.15, color="light", width=0.9)
        middle = x + 2.12
        say(c, (middle, 8.3), HEADS[k], "center", BRAKE)
        q = (middle, 6.7)
        seats(c, *q, 0.9, 90, "S" if k == 1 else "I", True if k == 1 else None)
        if k == 2:
            c.segment((q[0], q[1] - 0.45), (q[0], q[1] + 0.12), color="ink", width=2.6)
        at = small(c, x + 0.75, 2.45, 3.1, 2.35, (0, 12), (0, 1.1))
        if k < 2:
            law = (same, other)[k]
            line(c, at, same, 0, 12, FREE, 1.4, "dashed", power=2)
            line(c, at, lambda s, f=law: f(s, 1), 0, 12, BRAKE, 2.2, power=2)
        else:
            c.path([at(0, 1), at(12, 1)], color=FREE, width=1.4, dash="dashed")
            line(c, at, lambda t: math.exp(-0.25 * t), 0, 12, BRAKE, 2.2)
        c.text((x + 0.5, 3.6), "rate", angle=90)
        say(c, (x + 2.3, 2.15), "time" if k == 2 else "substrate", "center")
        for j in range(2):
            say(c, (middle, 1.25 - 0.5 * j), TESTS[k][j], "center")
