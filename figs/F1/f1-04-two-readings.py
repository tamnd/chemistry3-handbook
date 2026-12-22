"""F1, Chapter 4, fig:slo-two-readings. The steepest and the flattest line through two readings with an error."""

import math

from _f1_04 import OTHER, SLOPE, SUGAR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ERR, TRUE = 0.1, -0.03                                 # degrees, degrees per minute
RUNS = (15.0, 30.0)                                    # min
assert [round(math.sqrt(2) * ERR / d, 3) for d in RUNS] == [0.009, 0.005]
assert [[round(TRUE + s * 2 * ERR / d, 3) for s in (-1, 1)] for d in RUNS] == [[-0.043, -0.017], [-0.037, -0.023]]


@figure("f1-04-two-readings", size=(FULL, 2.4), kind="graph",
        alt="Two graphs, each with two readings that have a bar of 0.1 degrees up and down. The steepest line goes from the top of the "
            "first bar to the foot of the second, and the flattest from the foot of the first to the top of the second. Between "
            "readings 15 minutes apart the two lines open wide. Between readings 30 minutes apart they lie closer together.")
def two_readings(c):
    for i, d in enumerate(RUNS):
        x0 = 10.6 * i
        f = ph.Frame(c, (-4, 36), (-1.5, 0.35), box=(x0, 0, x0 + 9.6, 5.4))
        f.axes("", "", "", "", xticks=(0, 15, 30), yticks=(0, -0.5, -1, -1.5), yticklabels=None if i == 0 else [""] * 4, over=0.2)
        for sign, colour in ((1, SLOPE), (-1, OTHER)):
            s = TRUE - sign * 2 * ERR / d
            c.segment(f(-3, sign * ERR - 3 * s), f(35, sign * ERR + 35 * s), color=colour, width=1.2)
        for t in (0, d):
            y = TRUE * t
            c.segment(f(t, y - ERR), f(t, y + ERR), color=SUGAR, width=1.4)
            for e in (-ERR, ERR):
                c.segment(f(t - 0.6, y + e), f(t + 0.6, y + e), color=SUGAR, width=1.4)
            c.point(f(t, y), color=SUGAR, r=2.6)
        c.text((x0 + 4.8, 6.1), f"{d:g} minutes apart", pos="center")
    c.text(f(3, -1.05), "steepest", pos="right", color=SLOPE, gap=0)
    c.text(f(3, -1.3), "flattest", pos="right", color=OTHER, gap=0)
    c.text((0, -1.25), "change of the turn (degrees)", pos="right", color=SUGAR, gap=0)
    c.text((20.2, -1.25), "time (min)", pos="left", gap=0)
