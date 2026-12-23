"""P4, Chapter 2, fig:fad-the-point-that-decides. The line over the power, in percent, against the hydroxide; the part that is too fast."""

import math

from _p4_02 import FOOT, FULL, OH, PALE, SLOPE, UNDER, frame, line21, page, power21

from chb.figlib import figure

FAST = (math.log(2) - FOOT) / SLOPE           # half-life of one minute by the line
apart = lambda x: 100 * (line21(x) / power21(x) - 1)      # noqa: E731
assert [round(apart(x)) for x in (0.002, 0.004, 0.04, 0.08)] == [50, 16, 9, 26] and round(FAST, 2) == 0.06


@figure("p4-02-the-point-that-decides", size=(FULL, 2.4), kind="graph",
        alt="The difference between line and power in percent, against the hydroxide on an axis of logarithms from 0.0015 to 0.1 mol/L. It is near zero at the "
            "three measured points, climbs to 50 percent at 0.002 on the left and to 26 percent at 0.08 on the right. The region above 0.06 is grey: too fast.")
def decides(c):
    page(c, FULL, 2.4)
    lg = math.log10
    f = frame(c, (lg(0.0018), -1), (-5, 60), (1.2, 0.9, 11.0, 5.3))
    a, b = f(lg(FAST), -5), f(-1, 60)
    c.path([(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])], closed=True, color=None, fill=PALE, layer=UNDER)
    f.axes("[\\mathrm{OH^-}]_0", "\\text{line over power}", "mol/L", "\\%", xticks=[lg(v) for v in (0.002, 0.004, 0.008, 0.016, 0.024, 0.04, 0.08)],
           xticklabels=["0.002", "0.004", "0.008", "0.016", "0.024", "0.04", "0.08"], yticks=(0, 20, 40, 60), yticklabels=["0", "+20", "+40", "+60"], over=0.2)
    c.segment(f(lg(0.0018), 0), f(-1, 0), color="muted", width=0.8)
    f.curve(lambda x: apart(10 ** x), lg(0.0018), -1, color="ink", width=1.6)
    for x in OH:
        c.point(f(lg(x), apart(x)), color="ink", r=2.4)
    for x in (0.002, 0.004, 0.04, 0.08):
        c.point(f(lg(x), apart(x)), color="accent", hollow=True, r=2.6)
    c.text(f(lg(0.002), 50), "the best question", pos="right", gap=6, color="accent")
    c.text(f(lg(0.0139), 9), "measured", pos="center")
    c.text(((a[0] + b[0]) / 2, 4.6), "too fast", pos="center", color="muted")
