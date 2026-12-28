"""T6, Chapter 13, section 1. The still picture of the moving figure."""

from _t6 import TUBE, curve, mark, page, plot, says, words
from _t6_13 import LIVE, left, turned

from chb.figlib import FULL, figure

H = 2.75


@figure("t6-13-half-life-slide", size=(FULL, H), kind="graph",
        alt="Activity and conversion of a tube on each day of a year, for a half-life of 100 days and k tau 3 at the start. The activity falls to one half on day 100, a quarter on day 200 and an eighth on day 300. The conversion falls from 0.950 to 0.777, 0.528 and 0.313.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 10.6, 6.0), (0, 365), (0, 1), (0, 100, 200, 300), (0, 0.25, 0.5, 0.75, 1), "day", "activity and conversion", grid=True)
    curve(c, at, left, 0, 365, colour=LIVE, width=2.0, dash="dashed")
    curve(c, at, lambda t: turned(3 * left(t)), 0, 365, colour=TUBE, width=2.4)
    for t in (100, 200, 300):
        x, y = at(t, left(t))
        mark(c, x, y, LIVE)
        x, y = at(t, turned(3 * left(t)))
        mark(c, x, y, TUBE)
        words(c, x + 0.1, y + 0.3, f"{turned(3 * left(t)):.3f}", pos="right", gap=0)
    words(c, 10.75, at(365, turned(3 * left(365)))[1] + 0.15, "conversion", pos="right", colour=TUBE)
    words(c, 10.75, at(365, left(365))[1] - 0.05, "activity", pos="right", colour=LIVE)
    says(c, 13.35, 0.2, "model, computed")
