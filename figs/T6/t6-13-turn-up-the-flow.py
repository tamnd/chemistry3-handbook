"""T6, Chapter 13, section 4. The still picture of the moving figure."""

from _t6 import TANK, WRONG, mark, page, plot, says, words
from _t6_13 import after, cells_at, food_at

from chb.figlib import FULL, figure

H = 2.7


@figure("t6-13-turn-up-the-flow", size=(FULL, H), kind="graph",
        alt="Cells in the tank over 96 hours after the flow was turned up from 0.45 per hour, for three new flows. At 0.48 the cells fall slowly to a new steady value of 3.8 grams per litre. At 0.55 they fall to 2.6 after 8 hours, 1.0 after a day and nearly nothing after four days. At 0.60 it goes about twice as fast.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 10.4, 5.6), (0, 96), (0, 5), (0, 24, 48, 72, 96), (0, 1, 2, 3, 4, 5), "hours after the change", "cells, g/L", grid=True)
    for d, col, dash in ((0.48, TANK, "solid"), (0.55, WRONG, "solid"), (0.60, WRONG, "dashed")):
        x, s, pts = cells_at(0.45), food_at(0.45), []
        for h in range(97):
            pts.append(at(h, x))
            x, s = after(d, x, s, 1, step=0.01)
        c.path(pts, color=col, width=2.3, dash=dash)
        if d == 0.55:
            for h in (8, 24, 48, 96):
                mark(c, *pts[h], col)
    words(c, 10.55, at(0, 3.85)[1], ["0.48 1/h: a new", "steady state"], pos="right", colour=TANK)
    words(c, *at(29, 1.35), "0.55 1/h", pos="right", colour=WRONG)
    words(c, *at(4.5, 0.5), "0.60", pos="right", colour=WRONG)
    says(c, 13.35, 0.2, "model, computed")
