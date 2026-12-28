"""T3, Chapter 2, fig:hzx-error-natural-and-made. One salt from the sea and from an acid and a base, with the same lattice."""

import math

from _t3 import GONE, GREY, MAIN, MASS, WATER, cross, page, tint, words
from _t3_02 import rect, tub
from chb.figlib import FULL, figure


@figure("t3-02-error-natural-and-made", size=(FULL, 3.4), kind="crystal",
        alt="Two ways side by side. Left: a flat pan of sea water in the sun. Right: a cup with the words acid and a cup with the "
            "word base, and an arrow. Each way ends at a square piece of a lattice of small and large balls in turn. The two pieces"
            " are the same. Beside each lie a few marks of another kind, the rest that came along, and they differ.")
def views(c):
    page(c, FULL, 3.4)
    def lattice(x, y):
        for i in range(6):
            for j in range(4):
                big = (i + j) % 2 == 0
                c.circle((x + 0.44 * i, y + 0.44 * j), 0.26 if big else 0.15, fill=tint(MASS if big else GONE, 0.45), color=MASS if big else GONE, width=0.8, layer=MAIN)
    c.circle((1.3, 7.4), 0.42, fill=tint("#D9A400", 0.4), color="#8F5B00", width=1.0)
    for k in range(8):
        a = math.pi * k / 4
        c.segment((1.3 + 0.55 * math.cos(a), 7.4 + 0.55 * math.sin(a)), (1.3 + 0.75 * math.cos(a), 7.4 + 0.75 * math.sin(a)), color="#8F5B00", width=1.0)
    c.polygon([(1.55, 5.75), (5.05, 5.75), (5.2, 6.15), (1.4, 6.15)], fill=tint(WATER, 0.6), color=WATER, width=1.0)
    words(c, 3.3, 6.65, "sea water dries")
    tub(c, 8.6, 5.6, 1.3, 0.95)
    tub(c, 11.4, 5.6, 1.3, 0.95)
    words(c, 8.6, 6.95, "acid")
    words(c, 11.4, 6.95, "base")
    words(c, 10.0, 6.0, "+")
    for x in (3.3, 10.0):
        c.arrow((x, 5.35), (x, 4.4), color="ink", width=1.3)
        lattice(x - 1.1, 2.5)
    words(c, 6.65, 3.2, ["the same", "lattice"])
    c.segment((6.65, 0.5), (6.65, 2.3), color="light", width=0.8)
    c.segment((6.65, 4.0), (6.65, 7.9), color="light", width=0.8)
    for k in range(5):
        cross(c, 1.7 + 0.3 * k, 1.55, 0.08, GREY, 1.0)
    for k in range(3):
        rect(c, 8.75 + 0.3 * k, 1.47, 8.91 + 0.3 * k, 1.63, GREY, GREY, 0.5, 0.8)
    words(c, 3.5, 1.55, "what came along", pos="right", colour=GREY)
    words(c, 9.75, 1.55, "what came along", pos="right", colour=GREY)
    words(c, 6.65, 0.35, "large ball: chloride, small ball: sodium", colour=GREY)
