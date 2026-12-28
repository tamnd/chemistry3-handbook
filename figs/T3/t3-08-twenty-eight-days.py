"""T3, Chapter 8, fig:dgr-twenty-eight-days. Three invented curves of a test of 28 days, with the window of ten days for the first one."""

from _t3 import GREY, MARK, RIGHT, ROUND, WRONG, page, says, tint, words
from _t3_03 import Paper
from _t3_08 import math, test_curve

from chb.figlib import FULL, figure


@figure("t3-08-twenty-eight-days", size=(FULL, 3.4), kind="graph",
        alt="Three curves over 28 days with a dashed line at 60 percent. Curve A rises steeply and reaches the line in its window "
            "of ten days, drawn as a grey band. Curve B rises slowly and reaches the line on day 24, when its window has long been "
            "closed. Curve C stays at 25 percent.")
def views(c):
    page(c, FULL, 3.4)
    f = Paper(c, (1.5, 10.9), (1.65, 7.6), (0, 28), (0, 100))
    CURVES = (("A", 3, 0.2, 85, RIGHT), ("B", 4, 0.06, 85, ROUND), ("C", 8, 0.05, 40, WRONG))
    def day_of(v, start, speed, top):
        return start - math.log(1 - v / top) / speed
    a = day_of(10, 3, 0.2, 85)
    c.polygon([f.at(a, 0), f.at(a + 10, 0), f.at(a + 10, 100), f.at(a, 100)], fill=tint(GREY, 0.8), color=None)
    f.bottom([0, 7, 14, 21, 28], "days")
    f.left([0, 20, 40, 60, 80, 100], "percent of the theoretical oxygen")
    c.segment(f.at(0, 60), f.at(28, 60), color="ink", width=1, dash="dashed")
    words(c, f.at(0.3, 0)[0], f.at(0, 64)[1], "the mark: 60", pos="right")
    for name, start, speed, top, ink in CURVES:
        c.path([f.at(0.25 * i, test_curve(0.25 * i, start, speed, top)) for i in range(113)], color=ink, width=2)
        v = test_curve(28, start, speed, top)
        words(c, 11.05, f.at(0, v)[1], f"{name}: {v:.0f}", pos="right", colour=ink)
    b = day_of(10, 4, 0.06, 85)
    assert day_of(60, 3, 0.2, 85) < a + 10 and round(b + 10) == 16 and round(day_of(60, 4, 0.06, 85)) == 24
    for d, v in ((a, 10), (b, 10)):
        c.circle(f.at(d, v), 0.09, fill="white", color="ink", width=1.2, layer=MARK)
    words(c, f.at(a + 5, 0)[0], f.at(0, 95)[1], "window of A")
    says(c, 13.2, 0.35, "invented curves")
