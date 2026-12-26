"""T2, Chapter 11, fig:scd-history-vacuum-pan. Four pictures of the history of white sugar: the open kettle, the closed pan of Howard, the
pans of Rillieux, and the spinning drum."""

import math

from _t2 import BACK, FILL, GREY, HEAT, STILL, SUGAR, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import fire, pot, steam
from chb.figlib import FULL, figure


@figure("t2-11-history-vacuum-pan", size=(FULL, 2.6), kind="story",
        alt="Four panels: an open kettle over a fire, a closed pan with a pump, three pans in a row that hand on their vapour, and "
            "a drum that spins.")
def views(c):
    page(c, FULL, 2.6)
    xs = [1.75 + 3.32 * i for i in range(4)]
    for x, name, who in zip(xs, ("an open kettle", "a closed pan", "pans in a row", "a drum that spins"), ("before 1813", "Howard, 1813", "Rillieux, 1843", "one day, not forty"), strict=True):
        rect(c, x - 1.5, 1.5, x + 1.5, 5.6, colour=GREY, width=0.7, layer=BACK)
        words(c, x, 6.05, name)
        words(c, x, 1.05, who, colour="mutedtext")
    x = xs[0]
    pot(c, x - 0.85, 2.8, 1.7, 1.1, 0.7, colour="#6B3F1D", k=0.35)
    for d in (-0.45, 0, 0.45):
        fire(c, x + d, 1.95, 0.7)
    steam(c, x, 4.1, h=1.1, n=4, gap=0.35)
    x = xs[1]
    pot(c, x - 0.95, 2.3, 1.5, 1.9, 0.55, colour=STILL, k=0.75, lid=True)
    steam(c, x - 0.2, 3.45, h=0.55, n=3)
    c.path([(x - 0.2, 4.2), (x - 0.2, 4.75), (x + 1.0, 4.75), (x + 1.0, 3.6)], color=GREY, width=2.2)
    c.circle((x + 1.0, 3.25), 0.33, color="ink", width=1.2, fill=tint(WATER, 0.85))
    c.arrow((x + 1.0, 2.9), (x + 1.0, 2.25), color=WATER, width=1.2)
    x = xs[2]
    for i in range(3):
        pot(c, x - 1.35 + 0.95 * i, 2.5, 0.75, 1.3, 0.62 - 0.12 * i, colour=STILL, k=0.75 - 0.18 * i, lid=True)
        if i < 2:
            c.path([(x - 0.97 + 0.95 * i, 3.8), (x - 0.97 + 0.95 * i, 4.35), (x - 0.48 + 0.95 * i, 4.35), (x - 0.48 + 0.95 * i, 2.2), (x - 0.2 + 0.95 * i, 2.2), (x - 0.2 + 0.95 * i, 2.5)],
                   color=HEAT, width=1.1, arrow="->")
    c.path([(x + 0.93, 3.8), (x + 0.93, 4.6)], color=GREY, width=1.1, arrow="->")
    m = (xs[3], 3.55)
    c.circle(m, 1.1, color="ink", width=1.6, dash="dotted")
    c.circle(m, 1.03, color=None, fill=tint(SUGAR, 0.75), layer=BACK)
    c.circle(m, 0.72, color=SUGAR, width=0.8, fill="#FFFFFF", layer=FILL)
    c.arc(m, 0.42, 30, 300, color="ink", width=1.2, arrow="->")
    for a in (20, 110, 200, 290):
        p = math.radians(a)
        c.arrow((m[0] + 1.12 * math.cos(p), m[1] + 1.12 * math.sin(p)), (m[0] + 1.12 * math.cos(p) - 0.4 * math.sin(p), m[1] + 1.12 * math.sin(p) + 0.4 * math.cos(p)), color=STILL, width=1.2)
