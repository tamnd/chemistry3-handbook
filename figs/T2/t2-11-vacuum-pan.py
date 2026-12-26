"""T2, Chapter 11, fig:scd-vacuum-pan. A boiling pan for sugar as a model, cut open: steam below, syrup with crystals, the way of the vapour
to the condenser and to the pump, and a person."""

import random

from _t2 import BACK, GREY, HEAT, STILL, SUGAR, WATER, page, tint, words
from _t2_01 import person, rect
from _t2_11 import crystal, drop, steam
from chb.figlib import FULL, figure


@figure("t2-11-vacuum-pan", size=(FULL, 3.4), kind="apparatus",
        alt="A tall round vessel, cut open, with a person beside it. Steam goes into a coil near the bottom. Crystals swim in the "
            "syrup. Vapour leaves above, goes through a condenser with cold water, and a pump takes the rest of the air.")
def views(c):
    page(c, FULL, 3.4)
    x0, x1 = 2.6, 6.2
    m = (x0 + x1) / 2
    c.path([(x0, 6.2), (x0, 2.6), (m - 0.35, 1.5), (m - 0.35, 0.9), (m + 0.35, 0.9), (m + 0.35, 1.5), (x1, 2.6), (x1, 6.2), (x1 - 0.7, 7.0), (m + 0.35, 7.25), (m + 0.35, 7.8),
            (m - 0.35, 7.8), (m - 0.35, 7.25), (x0 + 0.7, 7.0)], closed=True, color="ink", width=1.6)
    c.path([(x0, 4.9), (x0, 2.6), (m - 0.35, 1.5), (m - 0.35, 0.9), (m + 0.35, 0.9), (m + 0.35, 1.5), (x1, 2.6), (x1, 4.9)], closed=True, color=None, fill=tint(STILL, 0.72), layer=BACK)
    rng = random.Random(8)
    for i in range(7):
        for j in range(3):
            crystal(c, 3.0 + 0.48 * i + rng.uniform(-0.05, 0.05), 3.55 + 0.45 * j + rng.uniform(-0.06, 0.06), 0.24, rng.uniform(0, 6))
    steam(c, m, 5.1, h=0.8, n=5, gap=0.5)
    for y in (2.55, 2.95):
        c.path([(x0 + 0.35, y), (x1 - 0.35, y)], color=HEAT, width=2.4)
    c.arrow((0.9, 2.75), (x0 + 0.3, 2.75), color=HEAT, width=1.6)
    words(c, 0.4, 3.15, "steam in", pos="right", colour=HEAT)
    c.arrow((m, 0.85), (m, 0.3), color=SUGAR, width=1.5)
    words(c, 0.4, 1.1, ["crystals", "in syrup"], pos="right", colour=SUGAR)
    c.path([(1.95, 1.1), (3.2, 1.1), (m - 0.1, 0.7)], color=SUGAR, width=0.6)
    # the way of the vapour
    c.path([(m, 7.8), (m, 8.2), (9.2, 8.2), (9.2, 7.3)], color=GREY, width=2.6)
    c.arrow((6.2, 8.2), (6.9, 8.2), color="ink", width=1.4)
    words(c, 6.6, 7.8, "vapour", colour="mutedtext")
    rect(c, 8.4, 4.6, 10.0, 7.3, colour="ink", fill=WATER, k=0.9, width=1.4)
    for i in range(3):
        for j in range(4):
            drop(c, 8.75 + 0.45 * i, 5.3 + 0.5 * j, r=0.07)
    c.arrow((11.3, 6.9), (10.0, 6.9), color=WATER, width=1.5)
    words(c, 11.4, 6.9, "cold water", pos="right", colour=WATER)
    words(c, 10.2, 5.9, "condenser", pos="right")
    c.arrow((9.2, 4.6), (9.2, 3.4), color=WATER, width=1.5)
    words(c, 9.2, 3.1, "warm water", colour=WATER)
    c.path([(10.0, 5.1), (11.2, 5.1)], color=GREY, width=2.0)
    c.circle((11.6, 5.1), 0.42, color="ink", width=1.3, fill=tint(GREY, 0.85))
    c.path([(11.38, 4.85), (11.38, 5.35), (11.95, 5.1)], closed=True, color="ink", width=0.9)
    words(c, 11.6, 4.4, "pump for the air")
    person(c, 7.35, 0.55, 1.8)
    c.segment((0.4, 0.55), (13.0, 0.55), color=tint(GREY, 0.3), width=0.8, layer=BACK)
    words(c, 0.4, 5.6, ["0.2 bar, so", "it boils at", "about 65 °C"], pos="right")
