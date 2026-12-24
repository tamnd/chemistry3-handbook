"""T1, Chapter 2, Section 4. A million points in a square, and one of them."""

from _t1 import BACK, GREY, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 2.35
N, SIDE, CELLS, WIN = 1000, 4.4, 10, 3.6
assert N * N == 10 ** 6


@figure("t1-02-ppm-square", size=(FULL, H), kind="drawing",
        alt="Left: a grey square that stands for a thousand times a thousand points. A small frame marks its lower right corner. Right: that corner, much larger, as a window with ten times ten points. One point is coloured and labelled 1 ppm.")
def way(c):
    page(c, FULL, H)
    x, y = 0.7, 1.15
    c.path([(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)], closed=True, width=1.0, fill=tint(GREY, 0.7), layer=BACK)
    words(c, x + SIDE / 2, y + SIDE / 2, ["1,000,000", "points"])
    words(c, x + SIDE / 2, y - 0.35, "1000 points")
    s = SIDE * CELLS / N
    c.circle((x + SIDE - s / 2, y + s / 2), 0.16, color=WATER, width=1.2)
    a, b = 7.6, 1.55
    c.path([(a, b), (a + WIN, b), (a + WIN, b + WIN), (a, b + WIN)], closed=True, color=WATER, width=1.4, fill="white", layer=BACK)
    c.segment((x + SIDE + 0.1, y + 0.17), (a, b + WIN), color=WATER, width=0.7, dash="dashed")
    c.segment((x + SIDE + 0.12, y - 0.04), (a, b), color=WATER, width=0.7, dash="dashed")
    d = WIN / CELLS
    for i in range(CELLS):
        for j in range(CELLS):
            one = (i, j) == (6, 3)
            c.circle((a + (i + 0.5) * d, b + (j + 0.5) * d), 0.12, color=WATER if one else GREY, width=0.5, fill=WATER if one else tint(GREY, 0.7))
    words(c, a + WIN / 2, b - 0.4, "one corner, much larger")
    c.segment((a + 6.5 * d + 0.12, b + 3.5 * d), (a + WIN + 0.25, b + 3.5 * d), color=WATER, width=0.8)
    words(c, a + WIN + 0.2, b + 3.5 * d, "1 ppm", pos="right")
