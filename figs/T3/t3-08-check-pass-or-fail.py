"""T3, Chapter 8, fig:dgr-check-pass-or-fail. Four invented curves for the check."""

from _t3 import GONE, RIGHT, ROUND, WRONG, page, says, words
from _t3_03 import Paper
from _t3_08 import test_curve

from chb.figlib import FULL, figure


@figure("t3-08-check-pass-or-fail", size=(FULL, 3.4), kind="graph",
        alt="Four curves over 28 days with a dashed line at 60 percent. P rises early and passes the line on about day 8. Q levels "
            "off at 45 percent. R stays at 2 percent. S begins on day 20, rises steeply and is at 56 percent on day 28.")
def views(c):
    page(c, FULL, 3.4)
    f = Paper(c, (1.5, 11.6), (1.65, 7.6), (0, 28), (0, 100))
    f.bottom([0, 7, 14, 21, 28], "days")
    f.left([0, 20, 40, 60, 80, 100], "percent of the theoretical oxygen", grid=True)
    c.segment(f.at(0, 60), f.at(28, 60), color="ink", width=1, dash="dashed")
    for name, start, speed, top, ink, dy in (("P", 3, 0.25, 85, RIGHT, 0), ("Q", 2, 0.25, 45, ROUND, -0.12), ("R", 1, 0.2, 2, WRONG, 0.05), ("S", 20, 0.15, 80, GONE, 0.12)):
        c.path([f.at(0.25 * i, test_curve(0.25 * i, start, speed, top)) for i in range(113)], color=ink, width=2)
        words(c, 11.75, f.at(0, test_curve(28, start, speed, top))[1] + dy, name, pos="right", colour=ink)
    assert round(test_curve(28, 20, 0.15, 80)) == 56
    says(c, 12.9, 0.35, "invented curves")
