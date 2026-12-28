"""P8, Chapter 11, fig:dlv-meeting-balls. The thin crowd round a grain that takes in what touches it"""

import math
import random

from _p8_11 import BACK, ORANGE, WATER, arrow, grain, grains, page, tint

from chb.figlib import figure


@figure("p8-11-meeting-balls", size=(5.3, 2.8), kind="particles",
     alt="Many small grey grains in water, simulated. A darker grain sits in the middle. Close around it hardly any other grains are left. Farther out the crowd becomes as dense as elsewhere. Arrows show that grains walk in from all sides.")
def meeting_balls(c):
    page(c, 5.3, 2.8)
    W, H, r = 13.3, 7.0, 0.15
    c.polygon([(0.1, 0.1), (W, 0.1), (W, H), (0.1, H)], fill=tint(WATER, 0.92), color=None, width=0, layer=BACK)
    rng = random.Random(8)
    M = (6.7, 3.55)
    TOUCH = 0.55
    spots = []
    tries = 0
    while tries < 2600:
        tries += 1
        p = (rng.uniform(0.35, W - 0.25), rng.uniform(0.35, H - 0.25))
        d = math.dist(p, M)
        if d > TOUCH and rng.random() < 0.2 * (1 - TOUCH / d) ** 2 and all(math.dist(p, q) > 2.3 * r for q in spots):
            spots.append(p)
    grains(c, spots, r)
    for a in (20, 95, 160, 215, 280, 330):
        q = math.radians(a)
        arrow(c, (M[0] + 1.75 * math.cos(q), M[1] + 1.75 * math.sin(q)), (M[0] + 0.75 * math.cos(q), M[1] + 0.75 * math.sin(q)), ORANGE, 1.6)
    grain(c, *M, 0.3, ORANGE, 0.35, 1.2)
