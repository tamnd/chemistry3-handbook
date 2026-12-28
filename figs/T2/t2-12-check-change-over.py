"""T2, Chapter 12, fig:mbr-check-change-over. Two invented exit curves with the same middle, for the check questions."""

from _t2 import GREY, WATER, page, says, words
from _t2_01 import graph
from _t2_12 import SALT, bed, rise

from chb.figlib import FULL, figure


@figure("t2-12-check-change-over", size=(FULL, 2.6), kind="graph",
        alt="Two exit curves against the time from 0 to 70 hours. Curve A is steep: 5 percent at 36 hours, half at 40, 95 percent "
            "at 44. Curve B is flat: 5 percent at 24 hours, half at 40, 95 percent at 56. A dashed line marks 5 percent.")
def views(c):
    page(c, FULL, 2.6)
    g = graph(c, (1.4, 1.5, 10.4, 5.6), (0, 70), (0, 1.05), [0, 10, 20, 30, 40, 50, 60, 70], [0, 0.25, 0.5, 0.75, 1], "time in hours", "gas at the exit, as a share of the entry")
    for half, ink in ((4, WATER), (16, SALT)):
        c.path([g(0.25 * i, rise(0.25 * i, 40, half)) for i in range(281)], color=ink, width=2.1)
        assert abs(rise(40 - half, 40, half) - 0.05) < 1e-9
    c.segment(g(0, 0.05), g(70, 0.05), color=GREY, width=0.8, dash="dashed")
    words(c, 10.6, g(0, 0.05)[1] + 0.05, "5 percent", pos="right", colour="mutedtext")
    words(c, *g(44.5, 0.6), "bed A", pos="right", colour=WATER)
    words(c, *g(28.5, 0.4), "bed B", pos="left", colour=SALT)
    says(c, 13.2, 0.35, "invented")
