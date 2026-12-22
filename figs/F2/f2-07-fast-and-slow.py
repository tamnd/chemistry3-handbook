"""F2, Chapter 7, fig:cry-fast-and-slow. The same solution in ice at once, and an hour on the bench."""

from _f2_07 import STEEL
from _f2_07_clean import ICE, conical, crystals, inner, lid, plate_crystal

from chb.figlib import FULL, figure

LEVEL = 4.6


def bath(c, at, w=12.0, h=5.4):
    """A bowl with water and ice; the flask is drawn into it afterwards."""
    x, y = at
    c.path([(x - w / 2 + 0.4, y + h - 0.8), (x - w / 2 + 1.4, y), (x + w / 2 - 1.4, y), (x + w / 2 - 0.4, y + h - 0.8)], closed=True, fill=ICE, color=None)
    for u, v, s in ((-4.4, 3.5, 1), (-3.9, 2.0, 0), (-3.0, 0.9, 1), (4.3, 3.4, 0), (3.9, 1.9, 1), (3.0, 0.8, 0), (-4.75, 4.6, 0), (4.8, 4.5, 1)):
        k = 0.2 if s else -0.15
        c.path([(x + u - 0.5, y + v - 0.45 + k), (x + u + 0.45, y + v - 0.45 - k), (x + u + 0.55, y + v + 0.4 - k), (x + u - 0.4, y + v + 0.45 + k)], closed=True, fill="white", color=STEEL, width=0.5)
    c.path([(x - w / 2, y + h), (x - w / 2 + 1.4, y), (x + w / 2 - 1.4, y), (x + w / 2, y + h)], width=1.3)


@figure("f2-07-fast-and-slow", size=(FULL, 2.6), panels=2, kind="apparatus",
        alt="Two conical flasks with the same level of liquid. Left: the flask stands in a bowl of ice, and a deep layer of tiny crystals lies on its ground. Right: the flask stands on the bench "
            "with a watch glass on top, and few crystals, five times as long, lie in it.")
def two(a, b):
    for c in (a, b):
        c.view(-8.6, 8.6, -0.9, 12.4)
        c.segment((-8.0, -0.12), (8.0, -0.12), color=STEEL, width=3.0)
    bath(a, (0, 0.05))
    y = 0.75
    conical(a, (0, y), level=LEVEL)
    crystals(a, lambda u, v: abs(u) < inner(6.4, 10.5, 1.15, v - y) - 0.2, (-3.1, 3.1, y + 0.12, y + 2.1), 420, 0.13, 4, 90, gap=1.15)
    conical(b, (0, 0), level=LEVEL)
    for p, s, t in (((-1.6, 0.36), 1.15, 3), ((1.45, 0.34), 1.2, -2), ((0.0, 0.95), 1.1, 14), ((-2.0, 1.1), 0.75, 48), ((2.05, 1.15), 0.7, -42), ((-0.4, 1.75), 0.95, -14), ((1.2, 1.75), 0.6, 28)):
        plate_crystal(b, p, s, t)
    lid(b, (0, 10.5))
