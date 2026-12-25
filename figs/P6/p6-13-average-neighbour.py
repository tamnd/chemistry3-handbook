"""P6, Chapter 13, fig:nei-average-neighbour. Four real neighbours, and four neighbours with the mean mark."""

from _p6_13 import FULL, GREY, MANY, SMALL, cell, page, words
from chb.figlib import figure


@figure("p6-13-average-neighbour", size=(FULL, 2.4), kind="drawing",
        alt="Left, a square with a question mark and four neighbours: three dark ones with +1 and a light one with -1. Right, the "
            "same square with four pale neighbours that all have 0.5.")
def f(c):
    page(c, FULL, 2.4)
    a = 1.15
    for x0, name, m in ((3.3, "four real neighbours", (1, 1, -1, 1)), (10.1, "four mean neighbours", (0.5,) * 4)):
        y0 = 3.35
        for (u, v), k in zip(((0, 1), (1, 0), (0, -1), (-1, 0)), m):
            x, y = x0 + a * u, y0 + a * v
            cell(c, x - a / 2, y - a / 2, a, k > 0, pale=k == 0.5)
            words(c, x, y, "0.5" if k == 0.5 else "$+1$" if k > 0 else "$-1$", color="white" if k == 1 else "ink")
        cell(c, x0 - a / 2, y0 - a / 2, a, False, edge=MANY, width=2.4)
        words(c, x0, y0, "?", color=MANY)
        words(c, x0, 0.55, name)
    words(c, 5.3, 4.3, "now", pos="right", color=GREY, size=SMALL)
    words(c, 12.05, 3.35, "always", pos="right", color=GREY, size=SMALL)
