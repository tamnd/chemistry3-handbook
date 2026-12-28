"""T3, Chapter 4, fig:svt-opening. A cube of sugar with its wall of sweet water, and the same glass after a turn of the spoon."""

import math

from _t3 import GONE, GREY, WATER, arrow, page, tint, words
from _t3_04 import glass

from chb.figlib import figure


@figure("t3-04-opening-sugar-in-still-water", size=(5.3, 3.5), kind="drawing",
     alt="Two glasses of water. In the left one a cube of sugar lies on the floor, with three shells of sweet water round it and thin wavy lines above it. In the right one a spoon stands in the water, two bent arrows show the turn, and small points of sugar are everywhere.")
def sugar(c):
    page(c, 5.3, 3.5)
    y, w, h, full = 1.35, 4.4, 6.2, 0.8
    for x in (3.4, 10.0):
        glass(c, x, y, w, h, full, pale=0.82)
    x = 3.4
    for k, t in ((3, 0.72), (2, 0.55), (1, 0.38)):
        c.rounded_rect(x - 0.6 - 0.24 * k, y + 0.03, x + 0.6 + 0.24 * k, y + 1.2 + 0.24 * k, 0.22, color=None, fill=tint(GONE, t))
    c.polygon([(x - 0.6, y + 0.03), (x + 0.6, y + 0.03), (x + 0.6, y + 1.2), (x - 0.6, y + 1.2)], fill="white", color="ink", width=1.1)
    for i in range(3):
        c.segment((x - 0.6, y + 0.32 + 0.29 * i), (x + 0.6, y + 0.32 + 0.29 * i), color="light", width=0.6)
        c.segment((x - 0.3 + 0.3 * i, y + 0.05), (x - 0.3 + 0.3 * i, y + 1.18), color="light", width=0.6)
    for k in (-0.75, -0.25, 0.25, 0.75):
        c.path([(x + k + 0.07 * math.sin(4.2 * s + 2 * k), y + 2.25 + 0.5 * s) for s in [i / 10 for i in range(41)]], color=GREY, width=0.7)
    words(c, x, 8.2, "still water")
    c.segment((x + 0.95, y + 0.75), (x + 1.3, y + 1.88), color="ink", width=0.7)
    words(c, x + 1.28, y + 2.0, ["wall"], colour=GONE)
    x = 10.0
    for k in range(70):
        u, v = (0.3 + k * 0.754878) % 1, (k * 0.569840) % 1
        c.circle((x - 2.0 + 4.0 * u, y + 0.2 + 4.5 * v), 0.045, fill=GONE, color=None)
    c.segment((x + 0.15, y + 1.3), (x + 1.27, y + 6.3), color=GREY, width=3.0)
    c.polygon([(x + 0.04 + 0.34 * math.cos(a) + 0.12 * math.sin(a), y + 0.95 + 0.52 * math.sin(a)) for a in [2 * math.pi * i / 30 for i in range(30)]], fill=tint(GREY, 0.6), color=GREY, width=1.0)
    for s, v in ((1, 1.5), (-1, 3.4)):
        c.path([(x + s * 1.55 * math.cos(a), y + v + s * 0.5 * math.sin(a)) for a in [math.radians(200 + 140 * i / 24) for i in range(25)]], color=WATER, width=1.6, arrow="->")
    words(c, x, 8.2, "one turn of a spoon")
    words(c, 3.4, 0.75, "a wall of sweet water")
    words(c, 10.0, 0.75, "no wall, and soon no cube")
