"""T1, Chapter 5, Problems. The water of a swimming pool with its filter."""

from _t1 import GONE, MASS, ROUND, WATER, arrow, page, tint, words
from _t1_05 import BACK, block, joint

from chb.figlib import FULL, figure

H = 2.5


@figure("t1-05-problem-name-the-points", size=(FULL, H), kind="drawing",
        alt="A pool. Its water goes down and to the left through a filter that keeps hair, leaves and dust. Behind the filter a small stream branches off to the drain. The rest goes on, meets fresh water at another point, and runs back into the pool.")
def way(c):
    page(c, FULL, H)
    c.path([(8.2, 3.9), (13.0, 3.9), (13.0, 5.35), (8.2, 5.35)], closed=True, color=None, fill=tint(WATER, 0.65), layer=BACK)
    c.path([(8.2, 5.75), (8.2, 3.9), (13.0, 3.9), (13.0, 5.75)], width=1.6)
    words(c, 10.6, 4.65, "pool")
    y, top = 1.9, 4.65
    arrow(c, [(10.6, 3.9), (10.6, y), (9.0, y)], "round")
    block(c, 7.9, y, "filter", 2.0, 1.1)
    words(c, 7.9, y - 0.95, "keeps hair, leaves, dust", colour="mutedtext")
    arrow(c, [(6.9, y), (3.47, y)], "round")
    joint(c, 3.3, y)
    arrow(c, [(3.13, y), (0.9, y)], "gone")
    words(c, 1.9, y - 0.4, "to the drain", colour=GONE)
    arrow(c, [(3.3, y + 0.17), (3.3, top - 0.17)], "round")
    joint(c, 3.3, top)
    arrow(c, [(0.5, top), (3.13, top)])
    words(c, 1.75, top + 0.35, "fresh water", colour=MASS)
    arrow(c, [(3.47, top), (8.2, top)], "round")
    words(c, 5.8, top + 0.35, "back into the pool", colour=ROUND)
