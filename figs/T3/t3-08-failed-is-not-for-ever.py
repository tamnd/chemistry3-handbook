"""T3, Chapter 8, fig:dgr-failed-is-not-for-ever. A curve that fails on day 28 and passes the mark on day 35."""

from _t3 import GREY, MARK, RIGHT, WRONG, page, says, tint, words
from _t3_03 import Paper
from _t3_08 import left, test_curve

from chb.figlib import FULL, figure


@figure("t3-08-failed-is-not-for-ever", size=(FULL, 3.1), kind="graph",
        alt="One curve stays at zero until day 25 and then rises. A vertical line on day 28 shows the end of the test at 29 "
            "percent, below the mark of 60. Behind it the curve goes on, dashed, and reaches the mark on day 35.")
def views(c):
    page(c, FULL, 3.1)
    f = Paper(c, (1.5, 12.6), (1.65, 6.8), (0, 56), (0, 100))
    c.polygon([f.at(28, 0), f.at(56, 0), f.at(56, 100), f.at(28, 100)], fill=tint(GREY, 0.85), color=None)
    f.bottom([0, 7, 14, 21, 28, 35, 42, 49, 56], "days")
    f.left([0, 20, 40, 60, 80, 100], "percent of the theoretical oxygen")
    c.segment(f.at(0, 60), f.at(56, 60), color="ink", width=1, dash="dashed")
    c.path([f.at(0.25 * i, test_curve(0.25 * i, 25, 0.15, 80)) for i in range(113)], color=WRONG, width=2.2)
    c.path([f.at(28 + 0.25 * i, test_curve(28 + 0.25 * i, 25, 0.15, 80)) for i in range(113)], color=RIGHT, width=2.2, dash="dashed")
    c.segment(f.at(28, 0), f.at(28, 100), color=GREY, width=1.2)
    assert round(test_curve(28, 25, 0.15, 80)) == 29 and test_curve(34, 25, 0.15, 80) < 60 < test_curve(35, 25, 0.15, 80)
    c.circle(f.at(28, test_curve(28, 25, 0.15, 80)), 0.1, fill="white", color="ink", width=1.3, layer=MARK)
    c.circle(f.at(34.24, 60), 0.1, fill="white", color="ink", width=1.3, layer=MARK)
    words(c, f.at(27, 0)[0], f.at(0, 29)[1], "day 28: 29 percent, failed", pos="left", colour=WRONG)
    words(c, f.at(35.5, 0)[0], f.at(0, 50)[1], "day 35: past the mark", pos="right", colour=RIGHT)
    words(c, f.at(14, 0)[0], f.at(0, 90)[1], "the test")
    words(c, f.at(42, 0)[0], f.at(0, 90)[1], "nobody looked here", colour="mutedtext")
    says(c, 12.9, 0.35, "invented curve")
