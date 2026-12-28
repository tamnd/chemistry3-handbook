"""T3, Chapter 4, fig:svt-who-wrote-it. An invented liquid with four marks and three users."""

import math

from _t3 import GREY, MASS, ROUND, WATER, arrow, page, tint, words
from _t3_04 import glass

from chb.figlib import figure


@figure("t3-04-check-who-wrote-it", size=(5.3, 3.4), kind="drawing",
     alt="At the top a card of an invented liquid with four marks from 1 to 10: comes back 9, health 3, fire 8, water and air 3. Below it three people. A laboratory: an open vessel on a table and a face beside it. A plant: a closed loop behind a wall. A painter at home: a wet wall in a room.")
def who(c):
    page(c, 5.3, 3.4)
    c.rounded_rect(2.2, 5.35, 11.3, 8.35, 0.12, color=GREY, width=0.9, fill=tint(GREY, 0.96))
    words(c, 2.5, 8.0, "an invented liquid", pos="right")
    words(c, 11.0, 8.0, "1 is bad, 10 is good", pos="left", colour="mutedtext", size="small")
    for k, (name, m) in enumerate((("comes back", 9), ("health", 3), ("fire", 8), ("water and air", 3))):
        y = 7.3 - 0.52 * k
        words(c, 5.6, y + 0.15, name, pos="left")
        c.polygon([(5.9, y), (10.4, y), (10.4, y + 0.3), (5.9, y + 0.3)], color="light", width=0.6)
        c.polygon([(5.9, y), (5.9 + 0.45 * m, y), (5.9 + 0.45 * m, y + 0.3), (5.9, y + 0.3)], fill=tint(MASS, 0.55), color=None)
        words(c, 10.65, y + 0.15, str(m), pos="right")
    for x, name in ((2.3, "in a laboratory"), (6.73, "in a plant"), (11.16, "at home")):
        c.rounded_rect(x - 2.05, 0.95, x + 2.05, 4.95, 0.12, color=GREY, width=0.8)
        words(c, x, 0.5, name)

    def person(x, y):
        c.circle((x, y + 1.35), 0.27, fill="white", color="ink", width=1.1)
        c.path([(x - 0.4, y), (x - 0.4, y + 0.6), (x - 0.22, y + 0.95), (x + 0.22, y + 0.95), (x + 0.4, y + 0.6), (x + 0.4, y)], color="ink", width=1.1)

    def vapour(x, y, h=0.8):
        for d in (-0.22, 0.05, 0.32):
            c.path([(x + d + 0.06 * math.sin(9 * s), y + h * s) for s in [i / 24 for i in range(25)]], color=GREY, width=0.8)

    c.segment((0.5, 1.9), (4.1, 1.9), color="ink", width=1.3)
    glass(c, 1.6, 1.93, 1.0, 1.0, 0.6)
    vapour(1.55, 2.75)
    person(3.2, 1.95)
    x = 6.0
    c.rounded_rect(x - 0.9, 2.0, x + 0.55, 3.2, 0.2, color="ink", width=1.2, fill=tint(WATER, 0.75))
    arrow(c, [(x + 0.2, 3.25), (x + 0.2, 4.1), (x - 0.6, 4.1), (x - 0.6, 3.25)], "round", ROUND, 1.8)
    c.polygon([(7.25, 1.3), (7.45, 1.3), (7.45, 4.6), (7.25, 4.6)], fill=tint(GREY, 0.5), color=GREY, width=0.7)
    person(8.1, 1.95)
    c.polygon([(9.5, 1.5), (10.35, 1.5), (10.35, 4.4), (9.5, 4.4)], fill=tint(WATER, 0.75), color=WATER, width=0.8)
    vapour(10.75, 2.1)
    vapour(10.75, 3.3)
    person(12.1, 1.95)
    c.segment((11.75, 2.6), (11.4, 3.2), color=GREY, width=2.6)
