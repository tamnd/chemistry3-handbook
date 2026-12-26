"""T1, Chapter 3, wrong ideas. The test with the lid: all arrows are cut. The amount of water is the same before and after."""

import math

from _t1 import FILL, GREY, WATER, arrow, page, tint, words

from chb.figlib import FULL, figure

H = 3.1
W, S, D = 3.9, 0.2, 0.3
DEEP = math.sqrt(2 * S * W * D)
assert abs(DEEP * DEEP / S / 2 - W * D) < 1e-9 and DEEP / S < W


def river(c, x, y, cut):
    """The river in its bed, a slope that is closed at both ends when the arrows are cut."""
    bed = lambda u: y + S * (W - u)
    if cut:
        c.path([(x + W, y), (x + W, y + DEEP), (x + W - DEEP / S, y + DEEP)], closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.6), layer=FILL)
        c.path([(x, bed(0) + 0.9), (x, bed(0)), (x + W, y), (x + W, y + 1.1)], width=1.5)
    else:
        c.path([(x, bed(0)), (x + W, y), (x + W, y + D), (x, bed(0) + D)], closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.6), layer=FILL)
        c.segment((x, bed(0)), (x + W, y), width=1.5)
        arrow(c, [(x - 1.0, bed(0) + 0.35), (x - 0.05, bed(0) + 0.16)], width=1.6)
        arrow(c, [(x + W + 0.05, y + 0.14), (x + W + 1.0, y - 0.05)], width=1.6)


def bottle(c, x, y):
    """A closed bottle, half full."""
    pts = [(0, 0), (1.1, 0), (1.1, 1.5), (0.75, 1.85), (0.75, 2.1), (0.35, 2.1), (0.35, 1.85), (0, 1.5)]
    c.path([(x, y), (x + 1.1, y), (x + 1.1, y + 0.85), (x, y + 0.85)], closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.6), layer=FILL)
    c.path([(x + u, y + v) for u, v in pts], closed=True, width=1.3)
    c.path([(x + 0.3, y + 2.1), (x + 0.8, y + 2.1), (x + 0.8, y + 2.32), (x + 0.3, y + 2.32)], closed=True, width=1.1, fill=tint(GREY, 0.4))


@figure("t1-03-error-steady-is-equilibrium", size=(FULL, H), kind="drawing",
        alt="Two columns, before and with all arrows cut. Upper row: a river runs down a slope in a layer of even depth, with an arrow in at the top and an arrow out at the bottom. With the arrows cut, the same water lies in a flat pool at the lower end. Lower row: a closed bottle, half full of water. With the arrows cut it looks the same, because it had none.")
def way(c):
    page(c, FULL, H)
    words(c, 4.7, 7.5, "before")
    words(c, 10.6, 7.5, "all arrows cut")
    c.segment((7.85, 0.4), (7.85, 7.6), color=GREY, width=0.7)
    words(c, 0.2, 5.6, "river", pos="right")
    words(c, 0.2, 5.15, "steady", pos="right", colour="mutedtext")
    words(c, 0.2, 2.2, "bottle", pos="right")
    words(c, 0.2, 1.75, "equilibrium", pos="right", colour="mutedtext")
    river(c, 2.75, 4.9, False)
    river(c, 8.7, 4.9, True)
    words(c, 10.65, 4.3, "it changes at once")
    bottle(c, 4.15, 0.9)
    bottle(c, 10.1, 0.9)
    words(c, 10.65, 0.4, "nothing changes")
