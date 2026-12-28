"""M3, Chapter 9, fig:lum-powder. A ray in a block of glass and in a heap of the same glass as powder."""

import math

import numpy as np
from _m3_09 import BACK, FILL, GLASS, grains, page, ray, rect, shrink, tint, words

from chb.figlib import FULL, figure

H = 2.75
COLOURS = "real"


@figure("m3-09-glass-and-its-powder", size=(FULL, H), kind="drawing",
        alt="Left a clear block of glass: a ray goes in at the top and leaves below, and at each of the two faces a thin ray turns back. Right a heap of many small grains of the same glass: "
            "three rays go in, change their direction at every grain and come out again at the top and at the sides.")
def powder(c):
    page(c, FULL, H)
    rect(c, 1.3, 1.6, 5.1, 4.6, colour="#5B8FA3", width=1.4, fill=GLASS, layer=BACK)
    ray(c, [(2.6, 6.4), (3.1, 4.6), (3.62, 1.6), (4.12, 0.75)], width=2.6)
    ray(c, [(3.1, 4.6), (3.6, 6.3)], width=0.9)
    ray(c, [(3.62, 1.6), (4.12, 4.6), (4.62, 6.3)], width=0.9)
    words(c, 1.15, 5.6, ["two faces"], pos="center", gap=0)
    words(c, 3.2, 0.35, "a block: clear")
    # the heap
    g = np.random.default_rng(11)
    heap = lambda x: 4.75 * math.exp(-(((x - 10.05) / 2.15) ** 4)) if abs(x - 10.05) < 3.1 else 0
    for cell in grains(7.0, 1.05, 13.1, 5.9, 0.52, 7):
        mx, my = sum(p[0] for p in cell) / len(cell), sum(p[1] for p in cell) / len(cell)
        if my < heap(mx) and my > 1.1:
            c.polygon(shrink(cell, 0.13), color="#7BA7B7", width=0.6, fill=tint("#CFE6EE", g.uniform(0.0, 0.75)), layer=FILL)
    c.segment((7.0, 1.02), (13.1, 1.02), color="muted", width=1.0, layer=BACK)
    ray(c, [(8.75, 6.5), (8.95, 4.55), (9.25, 4.25), (9.0, 3.75), (8.5, 3.6), (8.2, 3.95), (7.35, 4.85)], width=1.9)
    ray(c, [(10.0, 6.5), (10.05, 4.5), (9.8, 3.7), (10.15, 3.2), (9.9, 2.6), (10.45, 2.45), (10.75, 3.05), (10.55, 3.6), (10.85, 4.15), (10.65, 4.6), (10.95, 6.2)], width=1.9)
    ray(c, [(11.6, 6.5), (11.45, 4.3), (11.75, 3.7), (11.4, 3.3), (11.8, 2.9), (12.2, 3.05), (13.05, 3.75)], width=1.9)
    words(c, 10.05, 0.35, "the same glass as a powder: white")
