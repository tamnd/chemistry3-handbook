"""F1, Chapter 12, fig:apx-valley. The error of the slope of e^x at 1 from two points, against the step."""

import math

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOGS = [-16 + 0.125 * n for n in range(125)]


def error(lg):
    s = 10 ** lg
    return abs((math.exp(1 + s) - math.exp(1)) / s / math.e - 1)


DOTS = [(lg, math.log10(max(error(lg), 1e-11))) for lg in LOGS]
assert [f"{error(-n):.0e}" for n in (1, 2, 4)] == ["5e-02", "5e-03", "5e-05"] and error(-16) == 1 and f"{error(-15):.2f}" == "0.14"
assert min(max(e for lg, e in DOTS if abs(lg - m) <= 0.5) for m in range(-15, -1)) < -7.4 and -9 < min(DOTS, key=lambda d: d[1])[0] < -6.5


@figure("f1-12-difference-quotient", size=(FULL, 2.9), kind="graph",
        alt="A valley of dots on two log axes. The step runs from ten to the minus 16 to one, and the error from ten to the minus 10 to 1. From the right the "
            "dots go down along a straight line to about ten to the minus 8 at a step of ten to the minus 8. Further left they scatter and climb again "
            "to an error of one at ten to the minus 16.")
def difference_quotient(c):
    f = ph.Frame(c, (-16.3, 0), (-10.5, 0.4), box=(0, 0, 17.6, 9.2))
    xt, yt = (-16, -12, -8, -4, 0), (-10, -8, -6, -4, -2, 0)
    f.axes("s", "", "", "", xticks=xt, yticks=yt, over=0.3, xticklabels=tuple(rf"10^{{{v}}}" if v else "1" for v in xt),
           yticklabels=tuple(rf"10^{{{v}}}" if v else "1" for v in yt))
    c.text((0.3, 9.9), "error of the slope", pos="right", gap=0)
    c.polyline([f(-10.1, -10.1 - math.log10(2)), f(0, -math.log10(2))], color=EXACT, width=1.3, dash="dashed")
    c.points([f(lg, e) for lg, e in DOTS if e > -10.4], color=SHORT, r=1.7)
    c.text(f(-2.9, -7.2), "the bend of the curve", pos="center", color=EXACT)
    c.text(f(-12.9, -7.2), "the digits die", pos="center", color=SHORT)
    c.label(f(-1.9, -3.2), "s/2", pos="right", gap=3, color=EXACT)
