"""P8, Chapter 11, fig:dlv-two-clouds-overlap. Two grains with their clouds of ions, and the crowded place between them"""

import math
import random

from _p8_11 import BACK, GRAIN, RED, WATER, arrow, ion, page, sign, tint

from chb.figlib import figure


@figure("p8-11-two-clouds-overlap", size=(5.3, 2.4), kind="particles",
     alt="Two grey grains with minus charges stand near each other in salt water. Plus ions are dense around both grains and most dense in the gap between them. Blue arrows show water that streams into the gap from above and below. Red arrows push the grains apart.")
def two_clouds_overlap(c):
    page(c, 5.3, 2.4)
    rng = random.Random(3)
    A1, A2, BIG, REACH = (4.9, 3.05), (8.6, 3.05), 1.35, 0.55
    c.polygon([(0.1, 0.1), (13.3, 0.1), (13.3, 6.0), (0.1, 6.0)], fill=tint(WATER, 0.92), color=None, width=0, layer=BACK)
    for x, y in (A1, A2):
        c.circle((x, y), BIG, fill=tint(GRAIN, 0.6), color=GRAIN, width=1.0)
        for j in range(16):
            a = 2 * math.pi * (j + 0.5) / 16
            sign(c, x + 1.15 * math.cos(a), y + 1.15 * math.sin(a), -1, 0.13)
    spots = []
    def high(x, y):
        return sum(2.6 * math.exp(-(math.dist((x, y), q) - BIG) / REACH) for q in (A1, A2))
    for s, goal in ((1, 105), (-1, 42)):
        k = 0
        while k < goal:
            x, y = rng.uniform(0.3, 13.1), rng.uniform(0.3, 5.8)
            near = min(math.dist((x, y), A1), math.dist((x, y), A2)) - BIG
            if near < 0.12 or 5.95 < x < 7.55 and abs(y - 3.05) > 1.55 and abs(x - 6.75) < 0.35 or (abs(y - 3.05) < 0.3 and not 3.3 < x < 10.2):
                continue
            if rng.random() < math.exp(s * high(x, y)) / (30 if s > 0 else 1) and all(math.dist((x, y), q) > 0.21 for q in spots):
                ion(c, x, y, s, 0.1)
                spots.append((x, y))
                k += 1
    for y0, y1 in ((5.75, 4.7), (0.35, 1.4)):
        arrow(c, (6.75, y0), (6.75, y1), WATER, 3.0)
    for x0, x1 in ((3.2, 1.9), (10.3, 11.6)):
        arrow(c, (x0, 3.05), (x1, 3.05), RED, 3.0)
