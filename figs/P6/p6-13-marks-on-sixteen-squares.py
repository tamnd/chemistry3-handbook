"""P6, Chapter 13, fig:nei-sixteen. The neighbours of an inner square and of a corner square."""

from _p6_13 import FULL, GREY, MANY, STORE, WAY, around, page, rect, words
from chb.figlib import figure


@figure("p6-13-marks-on-sixteen-squares", size=(FULL, 2.4), kind="drawing",
        alt="Two grids of 16 squares. In the left one an inner square and the four squares around it are marked. In the right one "
            "the upper left corner square is marked, with the squares to its right and below, and the last squares of its row and "
            "of its column.")
def f(c):
    page(c, FULL, 2.4)
    a = 1.05
    for x0, i, name in ((1.4, 5, "an inner square"), (8.0, 0, "a corner square")):
        near = around(i)
        for j in range(16):
            r, k = divmod(j, 4)
            x, y = x0 + a * k, 1.15 + a * (3 - r)
            rect(c, x, y, x + a, y + a, color=GREY, width=0.8, fill=MANY if j == i else WAY if j in near else None, k=0.35 if j == i else 0.72)
            if j in near:
                words(c, x + a / 2, y + a / 2, str(near.index(j) + 1), color=WAY)
        words(c, x0 + 2 * a, 0.5, name)
    x, y = 8.0, 1.15
    c.path([(x - 0.08, y + 3.75 * a), (x - 0.55, y + 3.75 * a), (x - 0.55, y + 4 * a + 0.38), (x + 4 * a + 0.5, y + 4 * a + 0.38),
            (x + 4 * a + 0.5, y + 3.5 * a), (x + 4 * a + 0.06, y + 3.5 * a)], color=STORE, width=1.1, arrow="->")
    c.path([(x - 0.08, y + 3.3 * a), (x - 0.4, y + 3.3 * a), (x - 0.4, y - 0.3), (x + 0.5 * a, y - 0.3), (x + 0.5 * a, y - 0.04)], color=STORE,
           width=1.1, arrow="->")
