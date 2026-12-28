"""T3, Chapter 1, fig:www-three-views-a-leak. A wet wall, molecules on their way between the grains, and a box with one arrow."""

import random

from _t3 import GONE, GREY, MARK, WATER, arrow, dotted_box, page, tint, words
from _t3_01 import EARTH, rect
from chb.figlib import FULL, figure


@figure("t3-01-three-views-a-leak", size=(FULL, 2.55), kind="three-views",
        alt="A leak in three views. Left: the wall of a cellar with a dark wet patch and a puddle on the floor. Middle: round "
            "grains with water between them, and a few ochre molecules travel to the right with it. Right: a box with a dotted line"
            " round it and one arrow that leaves at the side.")
def views(c):
    page(c, FULL, 2.55)
    w, floor = 4.1, 1.35
    rect(c, 0.2, floor, 0.2 + w, 5.6, GREY, GREY, 0.9)
    for r in range(8):
        y = floor + 0.53 * r
        c.segment((0.2, y), (0.2 + w, y), color=tint(GREY, 0.5), width=0.6)
        for i in range(5):
            x = 0.2 + 0.41 + 0.82 * i + (0.41 if r % 2 else 0)
            if x < 0.2 + w - 0.05 and r < 8:
                c.segment((x, y), (x, min(y + 0.53, 5.6)), color=tint(GREY, 0.5), width=0.6)
    c.path([(1.0, floor), (1.1, 2.6), (1.5, 3.4), (2.2, 3.7), (2.9, 3.2), (3.3, 2.3), (3.4, floor)], closed=True, smooth=True, fill=tint(EARTH, 0.35), color=None, opacity=0.75)
    c.path([(0.6, floor), (1.0, floor - 0.13), (2.4, floor - 0.2), (3.7, floor - 0.12), (4.0, floor + 0.02), (2.4, floor + 0.12), (0.9, floor + 0.1)], closed=True, smooth=True, fill=tint(WATER, 0.6), color=WATER, width=0.8)
    words(c, 0.2 + w / 2, 0.45, "what you see")
    x0, x1 = 4.75, 8.85
    rect(c, x0, floor, x1, 5.6, GREY, WATER, 0.88)
    rng = random.Random(8)
    for r in range(4):
        for i in range(4):
            c.circle((x0 + 0.52 + 1.02 * i, floor + 0.53 + 1.06 * r), 0.37 + rng.uniform(-0.05, 0.04), fill=tint(EARTH, 0.55), color=EARTH, width=0.8)
    for r in range(3):
        y = floor + 1.06 * (r + 1)
        arrow(c, [(x0 + 0.25, y), (x1 - 0.2, y)], colour=WATER, width=0.9)
        for i in range(3):
            c.circle((x0 + 0.75 + 1.25 * i + 0.25 * r, y + 0.03), 0.09, fill=GONE, color=GONE, width=0.6, layer=MARK)
    words(c, (x0 + x1) / 2, 0.45, "what the particles do")
    rect(c, 9.75, 2.75, 11.35, 4.25, "ink", GREY, 0.92)
    words(c, 10.55, 3.5, "a store")
    dotted_box(c, 9.5, 2.5, 11.6, 4.5)
    arrow(c, [(11.35, 3.5), (13.1, 3.5)], "gone")
    words(c, 12.45, 3.95, "leak", colour=GONE)
    words(c, 11.3, 0.45, "how you write it")
