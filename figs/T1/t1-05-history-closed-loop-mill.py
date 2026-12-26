"""T1, Chapter 5, Section 4. The paper mill of Zülpich: its closed loop of water, before and after a box that takes the dissolved matter out."""

import random

from _t1 import BACK, GONE, MASS, ROUND, WATER, arrow, page, tint, words
from _t1_02 import card
from _t1_05 import NH3, block

from chb.figlib import FULL, figure

H = 3.3
EACH = 1000                                                              # mg/L for one dot
DOTS = {"before": 35000 // EACH, "after": 8000 // EACH}
assert DOTS == {"before": 35, "after": 8}


def glass(c, x, y, n, seed, w=1.7, h=2.0):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=tint(WATER, 0.75), layer=BACK)
    c.path([(x, y + h + 0.25), (x, y), (x + w, y), (x + w, y + h + 0.25)], width=1.3)
    spots = [(x + 0.2 + (w - 0.4) * i / 5, y + 0.2 + (h - 0.4) * j / 6) for i in range(6) for j in range(7)]
    random.Random(seed).shuffle(spots)
    for p in spots[:n]:
        c.circle(p, 0.075, color=None, fill=GONE)


@figure("t1-05-history-closed-loop-mill", size=(FULL, H), kind="story",
        alt="Two panels with the same mill. Old paper and fresh water come in, vapour and paper leave, and the water goes round. Before: the water has about 35,000 mg/L of dissolved matter, drawn as 35 dots in a glass. After: a box called kidney stands in the loop, matter leaves from it, and the water has about 8000 mg/L, drawn as 8 dots.")
def way(c):
    page(c, FULL, H)
    for x0, when, title in ((0.1, "before", "before"), (6.8, "after", "with a box in the loop")):
        card(c, x0, 0.75, x0 + 6.55, 8.3, title)
        a, y = x0 + 2.15, 6.0
        block(c, a, y, "mill", 1.6, 0.95)
        arrow(c, [(x0 + 0.2, y + 0.2), (a - 0.8, y + 0.2)])
        words(c, x0 + 0.2, y + 0.95, ["old paper,", "fresh water"], pos="right", gap=0, line=0.38, colour=MASS)
        arrow(c, [(a + 0.8, y + 0.2), (x0 + 4.3, y + 0.2)], colour=NH3)
        words(c, x0 + 4.4, y + 0.2, "thick paper", pos="right", gap=1, colour=NH3)
        arrow(c, [(a + 0.3, y + 0.48), (a + 0.3, y + 1.35)], "gone")
        words(c, a + 0.5, y + 1.15, "vapour", pos="right", gap=0, colour=GONE)
        b = y - 1.85
        if when == "before":
            arrow(c, [(a + 0.5, y - 0.48), (a + 0.5, b), (a - 0.5, b), (a - 0.5, y - 0.48)], "round")
            words(c, a - 0.7, b + 0.5, "water", pos="left", gap=0, colour=ROUND)
        else:
            block(c, a, b, "kidney", 1.5, 0.75, colour=NH3)
            arrow(c, [(a + 0.8, y - 0.2), (a + 1.3, y - 0.2), (a + 1.3, b), (a + 0.75, b)], "round")
            arrow(c, [(a - 0.75, b), (a - 1.3, b), (a - 1.3, y - 0.2), (a - 0.8, y - 0.2)], "round")
            words(c, a, y - 0.95, "water", colour=ROUND)
            arrow(c, [(a, b - 0.38), (a, b - 1.35)], "gone")
            words(c, a, b - 1.85, ["matter eaten", "by bacteria"], colour=GONE, line=0.38)
        glass(c, x0 + 4.2, 2.35, DOTS[when], 4)
        words(c, x0 + 5.05, 1.6, ["35,000" if when == "before" else "8000", "mg/L"], line=0.4)
    words(c, 6.73, 0.35, "one dot is 1000 mg/L of dissolved matter, given as the oxygen that burns it", colour="mutedtext")
