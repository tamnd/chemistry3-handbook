"""E1, Chapter 1, fig:soa-oil-makes-a-ball. The same area of oil as 16 circles, as 4 and as 1, and the length of its edge."""

import math

from _e1 import fat_drop, page, water
from _e1_01 import STRUT

from chb.figlib import FULL, figure

R = 1.3
SPOTS = {16: [(-1.55, 1.05), (-0.7, 1.35), (0.25, 1.1), (1.2, 1.3), (-1.2, 0.35), (-0.35, 0.5), (0.6, 0.3), (1.55, 0.5), (-1.6, -0.45), (-0.75, -0.35), (0.1, -0.35),
              (1.0, -0.5), (-1.25, -1.25), (-0.35, -1.15), (0.55, -1.25), (1.5, -1.2)], 4: [(-0.95, 0.7), (0.75, 0.9), (-0.75, -0.8), (0.95, -0.65)], 1: [(0, 0)]}


@figure("e1-01-oil-makes-a-ball", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures of the same oil in water. Sixteen small drops, whose edges together are four times as long as the edge of one large drop. "
            "Four drops, with twice the edge. One large drop.")
def oil_makes_a_ball(c):
    page(c, FULL, 2.2)
    for x, (n, spots) in zip((2.1, 6.73, 11.36), SPOTS.items(), strict=True):
        r = R / math.sqrt(n)
        assert len(spots) == n and math.isclose(n * r * r, R * R)
        times = n * r / R
        water(c, x - 2.0, 1.0, x + 2.0, 4.9, skin=False)
        for a in range(n):
            for b in range(a):
                assert math.dist(spots[a], spots[b]) > 2 * r
            fat_drop(c, (x + spots[a][0], 2.95 + spots[a][1]), r, 0.2)
        c.text((x, 5.2), STRUT + {16: "16 drops", 4: "4 drops", 1: "1 drop"}[n])
        c.text((x, 0.55), STRUT + (f"edge: {times:.0f} times" if times > 1 else "edge: the shortest"))
    for x in (4.42, 9.05):
        c.arrow((x - 0.24, 2.95), (x + 0.24, 2.95), width=1.1)
