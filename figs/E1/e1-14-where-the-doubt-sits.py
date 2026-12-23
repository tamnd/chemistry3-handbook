"""E1, Chapter 14, fig:day-doubt. The shares of the drop, the syringe and the tablet in the doubt of the result."""

from math import sqrt

from _e1 import page
from _e1_14 import bars, say

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ONE = 100 * sqrt(1 / 29**2 + 1 / 33**2)
VALUES = (ONE, ONE / sqrt(3), 3.0, 2.0, sqrt(ONE**2 / 3 + 9 + 4))


@figure("e1-14-where-the-doubt-sits", size=(WIDE, 2.55), kind="graph",
        alt="Five bars in percent of the result: the drops of one run 4.6, the drops of three runs 2.7, the syringe 3, the tablet 2, and all together with three "
            "runs 4.5.")
def doubt(c):
    assert [round(v, 1) for v in VALUES] == [4.6, 2.7, 3.0, 2.0, 4.5]
    page(c, WIDE, 2.55)
    f = ph.Frame(c, (0, 5), (0, 6), box=(1.35, 1.4, 10.5, 6.0))
    f.axes("", r"\text{doubt}", yunit=r"\%", xticks=[], yticks=[0, 2, 4, 6])
    bars(c, f, VALUES[:1], 0.62, "#E5E7EB", "#6B7280")
    bars(c, f, (0, *VALUES[1:4]), 0.62)
    bars(c, f, (0, 0, 0, 0, VALUES[4]), 0.62, "#F6C9A4", "#B45309")
    for k, (one, two) in enumerate((("drops,", "one run"), ("drops,", "three runs"), ("the", "syringe"), ("the", "tablet"), ("all, with", "three runs"))):
        x = f(k + 0.5, 0)[0]
        say(c, x, f(0, VALUES[k])[1] + 0.25, f"{VALUES[k]:.1f}")
        say(c, x, 1.0, one)
        say(c, x, 0.55, two)
