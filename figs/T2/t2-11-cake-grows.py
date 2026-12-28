"""T2, Chapter 11, fig:scd-cake-grows. Three moments of one filter from the side: the bare cloth, a thin cake and a thick cake."""

import random

from _t2 import BACK, STILL, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import SAND, bed, drop, grains
from chb.figlib import FULL, figure


@figure("t2-11-cake-grows", size=(FULL, 2.9), kind="three-views",
        alt="Three panels of the same cloth from the side. First only one row of grains lies on it and much liquid runs through. "
            "Then three rows, and less liquid. Then seven rows, and only drops.")
def views(c):
    page(c, FULL, 2.9)
    for x0, rows, name, wide in ((0.5, 1, "after a second", 9), (4.85, 3, "after a minute", 5), (9.2, 7, "after an hour", 0)):
        words(c, x0 + 1.9, 6.95, name)
        rect(c, x0, 1.9, x0 + 3.8, 6.4, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
        c.path([(x0, 6.5), (x0, 1.9)], color="ink", width=1.4)
        c.path([(x0 + 3.8, 6.5), (x0 + 3.8, 1.9)], color="ink", width=1.4)
        c.segment((x0, 1.85), (x0 + 3.8, 1.85), color=STILL, width=3.0, dash="dotted")
        grains(c, bed(x0 + 0.03, 1.95, x0 + 3.79, 1.95 + 0.3 * rows * 0.9 + 0.1, 0.15, seed=rows), 0.15)
        rng = random.Random(rows)
        for _ in range(12 - rows):
            c.circle((x0 + rng.uniform(0.3, 3.5), rng.uniform(2.5 + 0.28 * rows, 6.1)), 0.145, n=36, fill=tint(SAND, 0.55), color=SAND, width=0.6)
        if wide:
            for i in range(5):
                c.arrow((x0 + 0.5 + 0.7 * i, 1.65), (x0 + 0.5 + 0.7 * i, 0.75 if wide > 6 else 1.0), color=WATER, width=2.6 if wide > 6 else 1.3)
        else:
            for i, d in enumerate((0.1, 0.35, 0)):
                drop(c, x0 + 0.8 + 1.1 * i, 1.15 + d, r=0.1)
        words(c, x0 + 1.9, 0.35, {1: "runs like rain", 3: "runs like a tap", 7: "drips"}[rows], colour=WATER)
