"""T3, Chapter 1, fig:www-what-the-ground-does. Two cuts through the ditch: the whole lid, and the lid with holes and a trench."""

import random

from _t3 import BACK, GREY, MARK, WATER, arrow, page, tint, words
from _t3_01 import EARTH, cloud, drum, grass, house, rain, rect, tub
from chb.figlib import FULL, figure


@figure("t3-01-what-the-ground-does", size=(FULL, 3.0), kind="drawing",
        alt="Two cuts through the ground. Left: a tub in the clay with drums, closed with a whole lid of clay, and the water in it "
            "stands low. Right: the lid has two gaps, rain falls from two clouds, the water in the tub stands high, and a trench "
            "with gravel leads the water to the cellar of a house.")
def views(c):
    page(c, FULL, 3.0)
    g, deep = 5.1, 2.9
    for x, w in ((0.2, 5.0), (5.75, 7.5)):
        rect(c, x, 0.75, x + w, g, None, EARTH, 0.62, 0, layer=BACK)
        words(c, x + 0.62, 1.05, "clay")


    def tank(a, b, level):
        ditch = tub(a, b, g, deep, 0.5)
        c.polygon(ditch, fill=tint(EARTH, 0.86), color=EARTH, width=1.3)
        s = 0.5 * (deep - level) / deep
        c.polygon([(a + s, g - deep + level), ditch[1], ditch[2], (b - s, g - deep + level)], fill=tint(WATER, 0.5), color=WATER, width=0.8)
        rng = random.Random(4)
        for r in range(2):
            for i in range(4):
                drum(c, a + 0.72 + 0.44 * i, g - deep + 0.1 + 0.52 * r, 0.3, 0.4, lean=rng.uniform(-7, 7))


    tank(1.2, 4.3, 0.55)
    rect(c, 1.1, g - 0.35, 4.4, g + 0.12, EARTH, EARTH, 0.35, 1.0)
    grass(c, 1.15, 4.4, g + 0.12, seed=7)
    grass(c, 0.25, 1.05, g, seed=8)
    grass(c, 4.5, 5.15, g, seed=9)
    words(c, 2.75, g - 0.6, "a whole lid")
    tank(6.5, 9.6, 2.2)
    for a, b in ((6.4, 7.0), (7.45, 8.4), (8.85, 9.7)):
        rect(c, a, g - 0.35, b, g + 0.12, EARTH, EARTH, 0.35, 1.0)
    for x in (7.2, 8.65):
        arrow(c, [(x, g + 0.55), (x, g - 0.55)], colour=WATER, width=1.4)
    cloud(c, 7.2, 7.0, 1.2)
    cloud(c, 9.0, 7.05, 1.2)
    rain(c, 6.6, 9.7, 5.75, 6.55, 14)
    rect(c, 9.25, g - 1.45, 11.7, g - 1.05, GREY, "#FFFFFF", 0.0, 0.8)
    rng = random.Random(9)
    for i in range(22):
        c.circle((9.35 + 2.25 * (i + 0.5) / 22, g - 1.25 + rng.uniform(-0.1, 0.1)), 0.07, fill=tint(GREY, 0.4), color=GREY, width=0.4)
    house(c, 11.7, g, 1.2, 0.75, cellar=1.5)
    rect(c, 11.72, g - 1.48, 12.88, g - 1.25, None, WATER, 0.5, 0, layer=MARK)
    arrow(c, [(9.5, g - 1.7), (11.5, g - 1.7)], colour=WATER, width=1.4)
    words(c, 11.1, g - 2.1, "a trench with gravel")
    words(c, 12.3, g - 0.6, "cellar")
    words(c, 2.7, 0.35, "the plan")
    words(c, 9.5, 0.35, "after rain and a new part of town")
