"""F1, Chapter 7, fig:req-late-constant. A constant that is added at the end lifts the curve, and the rule for the slope fails."""

import math

from _f1_07 import B, C, FIELD, K2, field

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def lifted(t):
    return 60 * math.exp(-K2 * t) + 40


assert round(lifted(12)) == 55 and [round(v, 1) for v in (-K2 * 60 * math.exp(-K2 * 12), -K2 * lifted(12))] == [-1.7, -6.3]


@figure("f1-07-late-constant", size=(FULL, 2.9), kind="graph",
        alt="A field of short lines that fall more steeply the higher they are. One curve starts at 100, follows the lines and comes down to 6 after 24 hours. "
            "A dashed curve also starts at 100 but levels off at 40, and there it cuts across the lines.")
def late_constant(c):
    f = ph.Frame(c, (0, 24), (0, 105), box=(0, 0, 13.6, 6.6))
    field(c, f, lambda t, y: -K2 * y, [1 + 2 * i for i in range(12)], [8 + 12 * i for i in range(9)])
    f.axes("t", "", "h", "", xticks=(0, 6, 12, 18, 24), yticks=(0, 25, 50, 75, 100), over=0.3)
    c.curve(f.fn(lambda t: 100 * math.exp(-K2 * t)), color=B, width=2.0)
    c.curve(f.fn(lifted), color=C, width=2.0, dash="dashed")
    c.points([f(12, lifted(12))], color=C, r=3.2)
    c.text((14.2, f(24, lifted(24))[1] + 0.35), "added too late", pos="right", gap=0, color=C)
    c.label((14.2, f(24, lifted(24))[1] - 0.4), r"60\,\mathrm{e}^{-kt} + 40", pos="right", gap=0)
    c.text((14.2, f(24, 6.3)[1] + 1.3), "in its place", pos="right", gap=0, color=B)
    c.label((14.2, f(24, 6.3)[1] + 0.55), r"100\,\mathrm{e}^{-kt}", pos="right", gap=0)
    c.text((14.2, 6.0), "the rule", pos="right", gap=0, color=FIELD)
    c.label((14.2, 5.25), r"\mathrm{slope} = -k\,N", pos="right", gap=0)
    c.view(-0.9, 19.8, -1.1, 7.3)
