"""T1, Chapter 3, lab. The invented readings of the two slices. Both graphs have the same number of grams for each centimetre."""

from _t1 import MASS, SUGAR, page, words
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 3.3
HOURS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 24)
OPEN = (40.0, 38.5, 37.2, 36.0, 35.0, 34.1, 33.4, 32.7, 32.1, 28.9)
BOX = (112.4, 112.4, 112.4, 112.4, 112.4, 112.3, 112.4, 112.4, 112.5, 112.4)
DRY_PART = 0.62 * 40
assert f"{OPEN[-1] - DRY_PART:.1f}" == "4.1" and f"{OPEN[7] - OPEN[8]:.1f}" == "0.6" and f"{OPEN[0] - OPEN[-1]:.1f}" == "11.1"


@figure("t1-03-lab-bread-hour-by-hour", size=(FULL, H), kind="graph",
        alt="Two graphs above each other against the hours from 0 to 24. Upper graph, open slice: from 40.0 grams it falls to 38.5 after 1 hour, 32.1 after 8 hours and 28.9 after 24 hours, steep at first and then flat. A dashed line at 24.8 grams marks the dry stuff. Lower graph, closed box with slice: all points lie at 112.4 grams, one a tenth lower and one a tenth higher.")
def way(c):
    page(c, FULL, H)
    k = 0.23
    y0 = 3.2
    top = plot(c, (1.7, y0, 9.8, y0 + 18 * k), (0, 25), (24, 42), (), (24, 28, 32, 36, 40), "", "mass in g", grid=True)
    low = plot(c, (1.7, 1.15, 9.8, 1.15 + 6 * k), (0, 25), (110, 116), (0, 4, 8, 12, 16, 20, 24), (110, 114), "hours", "", grid=True)
    c.segment(top(0, DRY_PART), top(24.6, DRY_PART), color=SUGAR, width=1.4, dash="dashed")
    for at, ys, ink in ((top, OPEN, MASS), (low, BOX, "ink")):
        c.path([at(h, v) for h, v in zip(HOURS, ys)], color=ink, width=1.0)
        for h, v in zip(HOURS, ys):
            c.circle(at(h, v), 0.09, color=ink, fill="white", width=1.3)
    words(c, 10.0, top(0, 28.9)[1] + 0.1, "open slice: 28.9", pos="right", colour=MASS)
    words(c, 10.0, top(0, DRY_PART)[1], "dry stuff: 24.8", pos="right", colour=SUGAR)
    words(c, 10.0, low(0, 112.4)[1], "closed box: 112.4", pos="right")
    words(c, *top(1.4, 40.2), "40.0", pos="right")
    words(c, *top(8.6, 33.4), "32.1", pos="right")
