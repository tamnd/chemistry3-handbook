"""T1, Chapter 5, Problems. A fish tank with its filter, and a bucket once in a week."""

import math

from _t1 import GONE, GREY, MASS, WATER, arrow, page, tint, words
from _t1_02 import METAL
from _t1_05 import BACK, block

from chb.figlib import FULL, figure

H = 2.7


def fish(c, x, y, s=1.0, look=1):
    body = [(x + 0.42 * s * math.cos(t / 20 * math.pi), y + 0.2 * s * math.sin(t / 20 * math.pi)) for t in range(41)]
    c.path(body, closed=True, color="#B45309", width=1.0, fill=tint("#D9480F", 0.55))
    c.path([(x - 0.38 * s * look, y), (x - 0.68 * s * look, y + 0.2 * s), (x - 0.68 * s * look, y - 0.2 * s)], closed=True, color="#B45309", width=1.0, fill=tint("#D9480F", 0.4))
    c.circle((x + 0.22 * s * look, y + 0.05 * s), 0.03, fill="ink", color=None)


def bucket(c, x, y, colour):
    c.path([(x - 0.5, y + 0.95), (x - 0.36, y), (x + 0.36, y), (x + 0.5, y + 0.95)], closed=True, width=1.2, fill=tint(METAL, 0.6))
    c.path([(x - 0.46, y + 0.7), (x - 0.36, y), (x + 0.36, y), (x + 0.46, y + 0.7)], closed=True, color=None, fill=tint(colour, 0.6))
    c.path([(x + 0.5 * math.cos(t / 20 * math.pi), y + 0.95 + 0.5 * math.sin(t / 20 * math.pi)) for t in range(21)], width=0.9)


@figure("t1-05-problem-aquarium", size=(FULL, H), kind="drawing",
        alt="A fish tank with two fish. Its water goes round through a filter, where bacteria turn ammonia into nitrate. A quarter of the water, marked by a dashed line in the tank, is changed once in a week: one bucket with nitrate goes out, one with fresh water comes in.")
def way(c):
    page(c, FULL, H)
    x0, x1, lo, hi = 4.3, 9.2, 1.3, 4.3
    c.path([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x0, hi + 0.35), (x0, lo), (x1, lo), (x1, hi + 0.35)], width=1.6)
    q = hi - (hi - lo) / 4
    c.path([(x0, q), (x1, q)], color=GREY, width=1.1, dash="dashed")
    words(c, 6.75, (hi + q) / 2, "a quarter")
    fish(c, 5.8, 2.7)
    fish(c, 7.7, 2.05, 1.2, -1)
    block(c, 6.75, 5.75, "filter with bacteria", 3.6, 0.8)
    arrow(c, [(8.95, hi - 0.4), (8.95, 5.75), (8.55, 5.75)], "round")
    arrow(c, [(4.95, 5.75), (4.55, 5.75), (4.55, hi - 0.4)], "round")
    words(c, 6.75, 4.8, "all day")
    bucket(c, 1.6, 2.2, WATER)
    words(c, 1.75, 4.45, ["once in a week:", "fresh water"], colour=MASS)
    arrow(c, [(2.3, 2.75), (4.2, 2.75)])
    bucket(c, 11.8, 2.2, GONE)
    words(c, 11.6, 4.45, ["once in a week:", "water with nitrate"], colour=GONE)
    arrow(c, [(9.3, 2.75), (11.1, 2.75)], "gone")
    words(c, 6.75, 0.65, "in one week the nitrate grows by 5 mg in each litre", colour="mutedtext")
