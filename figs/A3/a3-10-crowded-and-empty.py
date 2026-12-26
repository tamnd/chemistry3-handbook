"""A3, Chapter 10: crowded and empty."""

import math
import random

from _a3_10 import ANALYTE, GREY, INK, ion, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-crowded-and-empty", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Two boxes. Left, air: many grey balls, and one blue ion that goes a zigzag way and stays near its start. Right, a "
            "vacuum: one single grey ball, and the blue ion flies straight from side to side.")
def crowded_and_empty(c):
    page(c, FULL, 2.35)
    rnd = random.Random(8)
    for x0, t in ((0.3, "in air"), (6.95, "in a vacuum")):
        c.rounded_rect(x0, 0.95, x0 + 6.2, 5.6, 0.1, color=INK, width=1.1)
        words(c, x0 + 3.1, 0.5, t)
    way = [(1.0, 3.2), (1.7, 3.55), (1.5, 4.3), (2.3, 4.05), (2.15, 3.1), (2.9, 2.75), (2.5, 2.05), (3.35, 2.2)]
    spots = []
    for (ax, ay), (bx, by), (dx, dy) in zip(way, way[1:], way[2:]):
        ux, uy = bx - ax, by - ay
        vx, vy = dx - bx, dy - by
        k, m = math.hypot(ux, uy), math.hypot(vx, vy)
        nx, ny = ux / k - vx / m, uy / k - vy / m
        n = math.hypot(nx, ny)
        spots.append((bx + 0.3 * nx / n, by + 0.3 * ny / n))
    near = [(way[i][0] + (way[i + 1][0] - way[i][0]) * j / 8, way[i][1] + (way[i + 1][1] - way[i][1]) * j / 8) for i in range(7) for j in range(9)]
    tries = 0
    while len(spots) < 62 and tries < 4000:
        tries += 1
        p = (rnd.uniform(0.55, 6.25), rnd.uniform(1.2, 5.35))
        if all(math.dist(p, q) > 0.46 for q in spots) and all(math.dist(p, q) > 0.36 for q in near) and math.dist(p, (3.6, 2.27)) > 0.4:
            spots.append(p)
    for p in spots:
        c.circle(p, 0.15, fill=tint(GREY, 0.6), color=GREY, width=0.7)
    c.path(way, color=ANALYTE, width=1.5)
    c.arrow(way[-2], way[-1], color=ANALYTE, width=1.5)
    ion(c, *way[0], 0.16)
    c.circle((11.2, 4.6), 0.15, fill=tint(GREY, 0.6), color=GREY, width=0.7)
    ion(c, 7.4, 3.2, 0.16)
    c.arrow((7.62, 3.2), (12.95, 3.2), color=ANALYTE, width=1.5)
