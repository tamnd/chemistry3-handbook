"""E3, Chapter 9, fig:nos-air-water-oil. One odorant between air, water and oil."""

import random

from _e3_09 import (
    FAT,
    FAT_LIGHT,
    FULL,
    GREY,
    SMELL,
    WATER,
    ball,
    figure,
    lines,
    page,
    tint,
    words,
)

NUMBER = {"air": 1, "water": 5, "oil": 30}


@figure("e3-09-air-water-oil", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="A closed glass with three layers of the same height. In the air at the top there is one ball, in the oil in the middle there are "
            "thirty and in the water below there are five.")
def layers(c):
    page(c, FULL, 2.6)
    rnd = random.Random(4)
    x0, x1 = 4.4, 9.1
    for name, y, color, fill in (("air", 4.2, GREY, "white"), ("oil", 2.3, FAT, FAT_LIGHT), ("water", 0.4, WATER, tint(WATER, 0.85))):
        c.polygon([(x0, y), (x1, y), (x1, y + 1.9), (x0, y + 1.9)], fill=fill, color=None)
        if name != "air":
            c.segment((x0, y + 1.9), (x1, y + 1.9), color=color, width=0.8)
        words(c, x0 - 0.35, y + 0.95, name, "left", color)
        places = []
        while len(places) < NUMBER[name]:
            p = (rnd.uniform(x0 + 0.25, x1 - 0.25), rnd.uniform(y + 0.25, y + 1.65))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.33 ** 2 for q in places):
                places.append(p)
        for p in places:
            ball(c, *p, 0.1)
        n = NUMBER[name]
        words(c, x1 + 0.35, y + 0.95, "one molecule" if n == 1 else f"{n} molecules", "right", SMELL)
    c.path([(x0, 6.35), (x0, 0.4), (x1, 0.4), (x1, 6.35)], color=GREY, width=1.6)
    c.segment((x0 - 0.15, 6.35), (x1 + 0.15, 6.35), color=GREY, width=3.2)
    lines(c, 1.7, 3.25, ("three layers", "of one size"), "mutedtext")
