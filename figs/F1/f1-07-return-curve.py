"""F1, Chapter 7, fig:req-return-curve. A to B and back, from two starts, with one resting value."""

import math

from _f1_07 import A, B, C

from chb.figlib import figure
from chb.figlib import physics as ph

KF, KR = 0.020, 0.030                                    # 1/min
END, HALF = 100 * KF / (KF + KR), math.log(2) / (KF + KR)
assert (round(END), round(HALF, 1)) == (40, 13.9)


def share(start, t):
    return END + (start - END) * math.exp(-(KF + KR) * t)


assert round(share(0, 30)) == 31 and round(share(0, HALF)) == 20 and round(share(100, HALF)) == 70


@figure("f1-07-return-curve", size=(4.55, 2.75), kind="graph",
        alt="The share of B in percent over 90 minutes. One curve rises from 0, one falls from 100, and both come to rest at 40. After 13.9 minutes they "
            "are at 20 and at 70, halfway.")
def return_curve(c):
    f = ph.Frame(c, (0, 90), (0, 105), box=(0, 0, 14.4, 7.6))
    f.axes("t", "", "min", "", xticks=(0, 13.9, 30, 45, 60, 75, 90), yticks=(0, 20, 40, 70, 100), over=0.35)
    c.text((0.4, 8.1), "percent B", pos="right", gap=0)
    c.segment(f(0, END), f(90, END), color=C, width=1.0, dash="dashed")
    c.helper(f(HALF, 0), f(HALF, 70))
    for y in (20, 70):
        c.helper(f(0, y), f(HALF, y))
    for start, colour, words, at in ((0, A, "start with A only", (20, 15)), (100, B, "start with B only", (20, 74))):
        c.curve(f.fn(lambda t, start=start: share(start, t)), color=colour, width=1.7)
        c.points([f(0, start), f(HALF, share(start, HALF))], color=colour, r=2.8)
        c.text(f(*at), words, pos="right", gap=0, color=colour)
    c.view(-1.1, 15.6, -0.9, 8.6)
