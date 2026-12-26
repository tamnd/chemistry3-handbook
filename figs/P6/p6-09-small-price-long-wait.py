"""P6, Chapter 9, fig:lef-small-price. Two ways to lie with a small price, and a high hill between them, warm and cold."""

from _p6_09 import (
    ENERGY,
    FULL,
    GREY,
    MANY,
    SMALL,
    STORE,
    WAY,
    arrow,
    exp,
    page,
    spin_arrow,
    words,
)
from chb.figlib import figure


def hill(u):
    """The height at u, from -2 to 2: two valleys at -1 and 1, the right one a little higher."""
    return 1.9 * exp(-((u / 0.42) ** 2)) + 0.8 * (abs(u) - 1) ** 2 * (abs(u) > 1) * 2.4 + 0.16 * (u > 0) * min(1, 2 * u)


@figure("p6-09-small-price-long-wait", size=(FULL, 2.45), kind="energy-profile",
        alt="Two energy curves, each with two valleys and a high hill between them. The right valley is a little higher than the left one. "
            "Left, warm: dots in both valleys and round arrows over the hill in both directions. Right, cold: nine dots in the left "
            "valley, three in the right one, and no arrow over the hill.")
def f(c):
    page(c, FULL, 2.45)
    for x, s, t, warm in ((3.5, "warm", "they go to and fro", True), (9.55, "cold", "no molecule gets over the hill", False)):
        k, y0 = 1.35, 1.35
        pts = [(x + k * u, y0 + 1.45 * hill(u)) for u in [-1.75 + 3.5 * i / 120 for i in range(121)]]
        c.path(pts, color=ENERGY, width=1.8)
        words(c, x, 5.85, s, color=STORE)
        words(c, x, 5.4, t, size=SMALL, color=GREY)
        for side, n in ((-1, 7 if warm else 9), (1, 5 if warm else 3)):
            for i in range(n):
                u = side + 0.17 * (i % 3 - 1)
                c.circle((x + k * u, y0 + 1.45 * hill(side) + 0.13 + 0.23 * (i // 3)), 0.09, color=WAY, fill=WAY, width=0.4)
        if warm:
            spin_arrow(c, x, 3.5, 1.15, 140, 40, color=MANY, width=1.5)
            spin_arrow(c, x, 3.5, 0.85, 50, 130, color=MANY, width=1.5)
        words(c, x - k, 0.85, "right way", size=SMALL)
        words(c, x + k, 0.85, "wrong way", size=SMALL)
    x, k = 9.55, 1.35
    lo, hi = 1.35, 1.35 + 1.45 * hill(1)
    c.segment((x - k, lo), (x + 2.75 * k, lo), color=GREY, width=0.5, dash="dashed")
    c.segment((x + k, hi), (x + 2.75 * k, hi), color=GREY, width=0.5, dash="dashed")
    words(c, 13.3, hi + 0.3, "small price", pos="left", size=SMALL, color=ENERGY)
    c.segment((6.75, 0.6), (6.75, 6.0), color=GREY, width=0.5)
    arrow(c, (x + 0.05, 1.45), (x + 0.05, 1.35 + 1.45 * hill(0) - 0.1), color=ENERGY)
    words(c, 6.73, 0.3, "Upward: energy of one molecule while it turns round. Not to scale.", size=SMALL, color=GREY)
