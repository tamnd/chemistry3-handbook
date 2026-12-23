"""P4, Chapter 2, fig:fad-line-that-must-break. Order zero as a line, and a busy enzyme that follows it and then bends."""

import math

from _p4_02 import BACK, FULL, USED, busy_curve, frame, page

from chb.figlib import figure

PTS = busy_curve(100, 5, 5, 26)


@figure("p4-02-line-that-must-break", size=(FULL, 2.5), kind="graph",
        alt="Units left against minutes. A straight line falls from 100 to zero at 20 minutes. A curve starts beside it, lies above it, and at "
            "20 minutes it still has 11 units. Then it bends and creeps to zero. A small graph on the right has the same curve on an axis of "
            "logarithms: it is bent at first and ends as a straight line.")
def broken(c):
    page(c, FULL, 2.5)
    f = frame(c, (0, 26), (0, 100), (1.05, 0.9, 7.4, 5.75))
    f.axes("t", "c", "min", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 25, 50, 75, 100), over=0.3)
    c.segment(f(0, 100), f(20, 0), color=BACK, width=1.2, dash="dash dot")
    c.path([f(*p) for p in PTS], color=USED, width=1.7)
    c.point(f(20, 11.04), color=USED, r=2.3)
    c.text(f(20, 11.04), "11 left", pos="above right", gap=4, color=USED)
    c.text(f(9.0, 47), "order zero", pos="below left", gap=2, color=BACK)
    c.text(f(9.0, 58.5), "busy enzyme", pos="above right", gap=2, color=USED)
    g = frame(c, (0, 26), (-1, 2), (9.4, 1.4, 12.9, 5.2))
    g.axes("t", "c", "min", xticks=(0, 10, 20), yticks=(-1, 0, 1, 2), yticklabels=["0.1", "1", "10", "100"], over=0.25)
    c.path([g(t, math.log10(v)) for t, v in PTS if v >= 0.1], color=USED, width=1.7)
    c.path([g(t, math.log10(100 - 5 * t)) for t in [0.2 * i for i in range(98)] if 100 - 5 * t > 1.5] + [g(19.9, math.log10(0.5))],
           color=BACK, width=1.0, dash="dash dot")
