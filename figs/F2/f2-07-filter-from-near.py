"""F2, Chapter 7, fig:cry-filter-from-near. A tangle of fibres, a grain above it, and water with ions that pass."""

import math
import random

from _f2_07 import PAPER, SAND, WATER, tint

from chb.figlib import WIDE, figure

FIBRES = [((-1, 3.5), (5, 2.6), (12, 4.1), (18, 3.0)), ((-1, 1.5), (6, 2.6), (11, 0.9), (18, 2.0)), ((2.2, 0.3), (3.4, 2.2), (2.4, 4.6)), ((7.0, 0.4), (8.4, 2.4), (7.4, 4.5)),
          ((12.2, 0.2), (11.4, 2.2), (13.2, 4.7)), ((15.2, 0.3), (16.0, 2.6), (14.8, 4.4))]


@figure("f2-07-filter-from-near", size=(WIDE, 2.5), kind="particles",
        alt="Crossed fibres of paper from the side. Two large grains lie on them from above and cannot pass. Small dots of two colours, water and ions, are above, between and below the "
            "fibres, and arrows show their winding way down.")
def near(c):
    c.view(-1.2, 18, -3.4, 10.2)
    c.path([(-1, -3.2), (17.8, -3.2), (17.8, 9.4), (-1, 9.4)], closed=True, color=None, fill=tint(WATER, 0.92))
    big = [((5.3, 6.55), 2.55), ((12.6, 6.5), 2.15)]
    r = random.Random(12)
    small, tries = [], 0
    while len(small) < 95 and tries < 9000:
        tries += 1
        p = (r.uniform(-0.7, 17.5), r.uniform(-3, 9.1))
        if all(math.dist(p, q) > s + 0.3 for q, s in big) and all(math.dist(p, q) > 0.75 for q in small):
            small.append(p)
    for i, p in enumerate(small):
        if i % 6 == 0:
            c.circle(p, 0.24, fill="white", color=SAND, width=1.3)
        else:
            c.circle(p, 0.15, fill=WATER, color=None)
    for f in FIBRES:
        c.path(f, color=PAPER, width=5.0, smooth=True)
    for q, s in big:
        c.path([(q[0] + s * k * math.cos(math.radians(a)), q[1] + s * k * math.sin(math.radians(a))) for a, k in
                ((0, 1), (40, 0.96), (75, 1.02), (120, 0.95), (165, 1.0), (205, 0.97), (250, 1.0), (285, 0.98), (325, 0.97))], closed=True,
               fill=tint(SAND, 0.45), color=SAND, width=1.0)
        c.text(q, "grain", gap=0)
    for x in (0.9, 9.7, 16.9):
        c.path([(x, 5.6), (x + 0.35, 3.4), (x - 0.3, 1.6), (x, -0.6)], color="ink", width=1.0, smooth=True)
        c.arrow((x, -0.5), (x + 0.02, -1.7), width=1.0)
