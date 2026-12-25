"""T1, Chapter 7, a wrong idea. The first bubble is not a piece of the liquid."""

from _t1 import page, words
from _t1_07 import BACK, WATER, chain, rect, rows_of, tint
from _t1_08 import cross

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.1


def bubble(c, x, y, r, kinds):
    c.circle((x, y), r, color=WATER, width=1.2, fill="white", layer=BACK)
    for (u, v, a), k in zip(((-0.42, 0.42, 20), (0.42, 0.45, -30), (0, 0, 70), (-0.42, -0.45, -20), (0.42, -0.42, 40)), kinds):
        chain(c, x + u * r, y + v * r, k, 0.1, a)


@figure("t1-07-error-same-composition", size=(FULL, H), kind="particles",
        alt="Two bubbles in the same liquid of half propane and half butane. The left bubble, crossed out, has two propane and two butane, like the liquid. The right bubble has four propane and one butane.")
def way(c):
    page(c, FULL, H)
    for x0, kinds, text in ((0.4, "PBBP", "a piece of the liquid"), (7.0, "PPPPB", "what comes")):
        x1 = x0 + 6.05
        rect(c, x0, 0.95, x1, 4.95, colour=None, fill=tint(WATER, 0.85), layer=BACK)
        rows_of(c, x0 + 0.05, 1.0, x0 + 1.7, 4.9, "PB" * 9, 2, 0.1, seed=3)
        rows_of(c, x1 - 1.7, 1.0, x1 - 0.05, 4.9, "PB" * 9, 2, 0.1, seed=8)
        bubble(c, (x0 + x1) / 2, 2.95, 1.22, kinds)
        words(c, (x0 + x1) / 2, 0.55, text)
    cross(c, 2.2, 1.7, 4.65, 4.2)
    pt.not_to_scale(c, (6.7, 0.12))
