"""P2, Chapter 2, fig:sol-water-share. One ion and its share of the water in ex:sol-crowded: 162 molecules, six of them near."""

import math
import random

from _p2_02 import M_NACL, M_WATER, cation, view_box, water

from chb.figlib import FULL, figure

SHARE = round((100 / M_WATER) / (2 * 1.00 / M_NACL))
assert SHARE == 162


@figure("p2-02-water-share", size=(FULL, 1.95), kind="particles",
        alt="A wide box with one sodium ion and 162 water molecules. Six of them touch the ion and have a darker rim. The "
            "other 156 fill the rest of the box.")
def water_share(c):
    wide, high, r = 20.0, 6.3, 0.2
    view_box(c, 0, 0, wide, high)
    centre = (wide / 2, high / 2)
    near = [(centre[0] + 0.72 * math.cos(math.radians(60 * k + 20)), centre[1] + 0.72 * math.sin(math.radians(60 * k + 20)))
            for k in range(6)]
    rnd = random.Random(4)
    # a loose grid with a hole for the ion; the places that lie farthest from a grid point too many are left out
    spots = []
    rows, cols = 9, 21
    for i in range(rows):
        for j in range(cols):
            p = ((j + 0.5 + 0.22 * (-1) ** i) * (wide - 0.8) / cols + 0.4, 0.1 + (i + 0.5) * (high - 0.2) / rows)
            if math.dist(p, centre) > 1.35:
                spots.append((p[0] + rnd.uniform(-0.12, 0.12), p[1] + rnd.uniform(-0.05, 0.05)))
    rnd.shuffle(spots)
    assert len(spots) >= SHARE - 6
    for p in spots[: SHARE - 6]:
        water(c, p, r, rnd.uniform(0, 360))
    for k, p in enumerate(near):
        c.circle(p, 0.33, color="ink", width=0.7, fill="white")
        water(c, p, r, 60 * k + 20)
    cation(c, centre, 0.34)
