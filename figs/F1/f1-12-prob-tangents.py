"""F1, Chapter 12, fig:apx-prob-tangents. A falling curve and three lines through one point: a chord, the tangent, and a line that is too flat."""

import math

from _f1_12 import EXACT, MORE, SHORT, THIRD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

K, T = 0.5, 1.5


def fall(t):
    return 4 * math.exp(-K * t)


P = fall(T)
S1 = (fall(5.0) - P) / (5.0 - T)       # through a second point of the curve
S2 = -K * P                            # the tangent
S3 = -1.55                             # crosses the curve
assert (round(P, 2), round(S1, 2), round(S2, 2)) == (1.89, -0.45, -0.94)
assert S3 < S2 < S1 < 0


@figure("f1-12-prob-tangents", size=(WIDE, 2.9), kind="graph",
        alt="A falling curve with a point P at 1.5 minutes. Three straight lines pass through P. Line 1 is the flattest and meets the curve a second time "
            "near 5 minutes. Line 2 touches the curve at P and lies below it on both sides. Line 3 is the steepest and crosses the curve at P.")
def prob_tangents(c):
    f = ph.Frame(c, (0, 6.4), (0, 4.4), box=(0, 0, 13.4, 9.6))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 1, 2, 3, 4), over=0.25, grid=True)
    c.text((13.9, 0), "min", pos="right", gap=0)
    c.text((0.3, 10.2), "mmol/L", pos="right", gap=0)
    c.curve(f.fn(fall, 0, 6.2), color=EXACT, width=2.0)
    for name, s, a, b, col, at in (("1", S1, 0, 5.6, MORE, 0), ("2", S2, 0, 3.4, SHORT, 0), ("3", S3, 0.05, 2.65, THIRD, 0)):
        c.segment(f(a, P + s * (a - T)), f(b, P + s * (b - T)), color=col, width=1.3)
    c.points([f(T, P)], color="ink", r=3.0)
    c.text(f(1.62, 2.12), "P", pos="right", gap=0)
    c.text(f(0.12, P - S1 * T + 0.0), "1", pos="below", gap=4, color=MORE)
    c.text(f(3.42, P + S2 * 1.9), "2", pos="right", gap=4, color=SHORT)
    c.text(f(2.62, P + S3 * 1.12), "3", pos="left", gap=5, color=THIRD)
