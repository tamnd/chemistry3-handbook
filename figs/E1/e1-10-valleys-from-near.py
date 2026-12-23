"""E1, Chapter 10, fig:glu-valleys-from-near. Two smooth surfaces seen from near: they touch at three points."""

from _e1_10 import country, ground, page, words

from chb.figlib import FULL, figure

TOUCH = (0.16, 0.5, 0.83)


@figure("e1-10-valleys-from-near", size=(FULL, 2.0), kind="drawing",
        alt="Two grey blocks, one above the other, whose sides have hills and valleys. The hills of the lower block meet hills of the upper one at three places, each marked with a red ring. "
            "Between these places there is white air.")
def near(c):
    page(c, FULL, 2.0)
    x0, x1, y = 0.2, 13.3, 2.6
    low, up = country(x0, x1, y)
    ground(c, low, 0.95)
    ground(c, up, 4.25)
    for t in TOUCH:
        k = min(range(len(low)), key=lambda i: abs(low[i][0] - (x0 + (x1 - x0) * t)))
        c.circle((low[k][0], (low[k][1] + up[k][1]) / 2), 0.2, color="#B91C1C", width=1.8)
    words(c, 0.45, 3.85, "the upper surface", pos="right", gap=0)
    words(c, 0.45, 1.3, "the lower surface", pos="right", gap=0)
    words(c, 4.5, 2.62, "air")
    words(c, 8.9, 2.55, "air")
    words(c, x0 + (x1 - x0) / 2, 0.45, "They touch at the three rings.")
