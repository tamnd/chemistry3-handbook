"""M2, Chapter 1, fig:cub-check-points. Two flat patterns with one marked point each: 1 circle + 1 triangle, and 2 circles + 1 triangle."""

from _m2_01 import FULL, GREY, ONE, TWO, W, mark, page, panel, tint, words
from chb.figlib import figure


def circle(c, p):
    c.circle(p, 0.24, fill=tint(ONE, 0.6), color=ONE, width=1.0)


def triangle(c, p, r=0.24):
    x, y = p
    c.polygon([(x - r, y - 0.6 * r), (x + r, y - 0.6 * r), (x, y + 1.1 * r)], fill=tint(TWO, 0.5), color=TWO, width=1.0)


@figure("m2-01-check-mark-the-points", size=(FULL, 1.85), kind="drawing",
        alt="Two patterns. Left: circles on a slanted net, with a triangle to the right of each circle. Right: rows of circles; a triangle stands over every second circle only. In each pattern one circle has a dark mark.")
def f(c):
    page(c, FULL, 1.85)
    for a, b in ((0.05, 6.67), (6.83, W - 0.05)):
        panel(c, a, 0.65, b, 4.6)
    for j in range(4):
        for i in range(5):
            x, y = 0.55 + 1.25 * i + 0.4 * (j % 4) * 0.7, 1.15 + 0.98 * j
            if x < 6.0:
                circle(c, (x, y))
                triangle(c, (x + 0.6, y)) if x + 0.6 < 6.4 else None
                if (i, j) == (2, 1):
                    mark(c, (x, y), 0.08)
    for j in range(3):
        for i in range(7):
            x, y = 7.35 + 0.92 * i, 1.1 + 1.3 * j
            circle(c, (x, y))
            if (i + j) % 2 == 0:
                triangle(c, (x, y + 0.58))
            if (i, j) == (3, 1):
                mark(c, (x, y), 0.08)
    words(c, 3.36, 0.28, "pattern 1", GREY)
    words(c, 10.12, 0.28, "pattern 2", GREY)
