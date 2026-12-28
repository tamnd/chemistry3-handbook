"""T6, Chapter 13, section 1. Three tubes with the same catalyst."""

from _t6 import GREY, TUBE, curve, mark, page, plot, says, words
from _t6_13 import left, turned

from chb.figlib import FULL, figure

H = 2.75


@figure("t6-13-fall-of-x", size=(FULL, H), kind="graph",
        alt="Conversion against days for three tubes whose activity has a half-life of 100 days. With k tau 6 at the start the curve is flat for a hundred days and ends near 0.38 after a year; with 3 it falls from 0.95 to 0.21; with 1 from 0.63 to 0.08. A dashed grey line is the activity.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 10.6, 6.0), (0, 365), (0, 1), (0, 50, 100, 150, 200, 250, 300, 350), (0, 0.2, 0.4, 0.6, 0.8, 1), "day", "conversion", grid=True, tick=str)
    curve(c, at, left, 0, 365, colour=GREY, width=1.4, dash="dashed")
    for start, dash in ((6, "solid"), (3, "solid"), (1, "solid")):
        curve(c, at, lambda t, s=start: turned(s * left(t)), 0, 365, colour=TUBE, width=2.0 if start == 3 else 1.6, dash=dash)
        x, y = at(100, turned(start * left(100)))
        mark(c, x, y, TUBE)
        x, y = at(365, turned(start * left(365)))
        words(c, x + 0.15, y + (0.0 if start != 1 else 0.05), rf"$k\tau$ = {start} at the start", pos="right")
    words(c, *at(172, 0.395), "activity", colour="mutedtext")
    says(c, 13.35, 0.2, "model, computed")
