"""M2, Chapter 1, fig:cub-problem-net. Circles on a square net, with triangles that point up in one column and down in the next one."""

from _m2_01 import FULL, ONE, TWO, W, page, tint
from chb.figlib import figure

D = 1.12


def kind(i):
    return "up" if i % 2 == 0 else "down"


assert kind(0) == kind(2) != kind(1)


@figure("m2-01-problem-flat-net", size=(FULL, 1.85), kind="drawing",
        alt="Four rows of circles on a square net. In the middle of each four circles stands a triangle. The triangles of the first column point up, those of the second column down, and so on in turn.")
def f(c):
    page(c, FULL, 1.85)
    x0 = (W - 11 * D) / 2
    for j in range(4):
        for i in range(12):
            c.circle((x0 + D * i, 0.66 + D * j), 0.21, fill=tint(ONE, 0.6), color=ONE, width=1.0)
    for j in range(3):
        for i in range(11):
            x, y, s = x0 + D * (i + 0.5), 0.66 + D * (j + 0.5), 1 if kind(i) == "up" else -1
            c.polygon([(x - 0.23, y - 0.15 * s), (x + 0.23, y - 0.15 * s), (x, y + 0.25 * s)], fill=tint(TWO, 0.5), color=TWO, width=1.0)
