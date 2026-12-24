"""T1, Chapter 5, the lab. The way of the water in one round: bottle, jug 1, filter and jug 2 on the scale, a fifth away, back into the bottle."""

import random

from _t1 import GONE, MASS, ROUND, WATER, arrow, page, tint, words
from _t1_02 import METAL, jug
from _t1_05 import bottle

from chb.figlib import FULL, figure

H = 3.45
SAND = "#B08D57"


def grains(c, x0, x1, y, n, seed=3):
    r = random.Random(seed)
    for k in range(n):
        c.circle((x0 + (x1 - x0) * (k + 0.5) / n, y + r.uniform(0, 0.1)), 0.055, color=None, fill=SAND)


@figure("t1-05-lab-salt-and-sand", size=(FULL, H), kind="drawing",
        alt="A bottle, filled to its brim, with the label: salt water, not for drinking. Its water goes into jug 1, where 10 g of salt and a teaspoon of sand come in. Then it goes through a filter that sits on jug 2, and the sand stays on the filter. Jug 2 stands on a pocket scale without the holder when the fifth is weighed. A fifth of the water is poured away. The rest goes back into the bottle, and fresh water fills it up to the brim.")
def way(c):
    page(c, FULL, H)
    floor = 2.55
    c.segment((0.2, floor - 0.03), (13.2, floor - 0.03), color=METAL, width=1.6)
    bottle(c, 0.55, floor, 1.75, 3.5, level=1, label=["salt water,", "not for", "drinking"])
    arrow(c, [(2.45, floor + 2.9), (4.15, floor + 2.9)])
    words(c, 3.2, floor + 3.25, "1. pour")
    jug(c, 3.75, floor, 1.9, 2.3, level=0.62)
    words(c, 4.55, floor + 0.35, "jug 1")
    grains(c, 3.95, 5.4, floor + 0.05, 14)
    arrow(c, [(5.0, floor + 4.25), (5.0, floor + 2.0)])
    words(c, 5.0, floor + 4.9, ["2. salt, 10 g,", "a spoon of sand"], colour=MASS)
    # the filter on jug 2
    x = 8.35
    jug(c, x - 0.95, floor + 0.35, 1.9, 2.1, level=0.5)
    words(c, x - 0.15, floor + 0.7, "jug 2")
    c.path([(x - 1.0, floor + 3.75), (x + 1.0, floor + 3.75), (x + 0.18, floor + 2.75), (x - 0.18, floor + 2.75)], closed=True, width=1.1, fill="white")
    c.path([(x - 0.62, floor + 3.38), (x + 0.62, floor + 3.38), (x + 0.14, floor + 2.82), (x - 0.14, floor + 2.82)], closed=True, color=None, fill=tint(SAND, 0.3))
    c.segment((x - 1.15, floor + 2.7), (x + 1.15, floor + 2.7), width=1.6)
    for k in range(3):
        c.circle((x, floor + 2.45 - 0.3 * k), 0.055, color=WATER, fill=WATER)
    arrow(c, [(6.3, floor + 2.9), (6.85, floor + 3.95), (8.05, floor + 3.95)])
    words(c, 7.4, floor + 4.55, ["3. filter:", "the sand stays"], pos="center")
    c.path([(x - 1.15, floor), (x + 1.15, floor), (x + 1.05, floor + 0.33), (x - 1.05, floor + 0.33)], closed=True, width=1.0, fill=tint(METAL, 0.4))
    words(c, 9.65, floor + 0.2, "pocket scale", pos="right", gap=0, colour="mutedtext")
    # away
    arrow(c, [(9.75, floor + 2.0), (11.6, floor + 2.0), (11.6, floor + 1.3)], "gone")
    words(c, 11.5, floor + 2.6, ["4. weigh again,", "pour a fifth away"], colour=GONE)
    words(c, 11.6, floor + 0.85, "sink", colour=GONE)
    # back
    arrow(c, [(x, floor - 0.1), (x, 1.35), (1.42, 1.35), (1.42, floor - 0.1)], "round", width=1.5)
    words(c, 4.9, 1.72, "5. the rest goes back", colour=ROUND)
    arrow(c, [(1.42, floor + 5.0), (1.42, floor + 3.65)])
    words(c, 0.4, floor + 5.35, "6. fresh water", pos="right", gap=0, colour=MASS)
    words(c, 1.62, floor + 4.5, "to the brim", pos="right", gap=0, colour=MASS)
    words(c, 6.73, 0.55, "on both jugs too: salt water, not for drinking", colour="mutedtext")
