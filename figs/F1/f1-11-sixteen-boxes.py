"""F1, Chapter 11, fig:cha-sixteen-boxes. A piece of air, cut into sixteen cubes with an edge of 10 nm."""

import math
import random

from _f1_11 import HEAVY, LIGHT
from _f1_11b import draw
from _f1_11c import BOX

from chb.figlib import FULL, figure, tint

RNG = random.Random(4)
COUNTS = [draw(RNG, BOX) for _ in range(16)]
S = 1.7


@figure("f1-11-sixteen-boxes", size=(FULL, 3.0), kind="particles",
        alt=f"A square of four by four boxes with dots for molecules. The boxes hold {', '.join(map(str, COUNTS))} molecules, together {sum(COUNTS)}. "
            "Beside the square: each box has 24 on average, give or take 5; all sixteen have 389, give or take 20.")
def sixteen_boxes(c):
    assert abs(sum(COUNTS) - 16 * BOX) < 2 * math.sqrt(16 * BOX)
    rng = random.Random(9)
    for i, n in enumerate(COUNTS):
        x, y = S * (i % 4), -S * (i // 4)
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=tint(LIGHT, 0.92), color="muted", width=0.7)
        spots = []
        while len(spots) < n:
            p = (x + rng.uniform(0.1, S - 0.1), y + rng.uniform(0.1, S - 0.1))
            if all(math.dist(p, q) > 0.15 for q in spots) and not (p[0] > x + S - 0.62 and p[1] > y + S - 0.48):
                spots.append(p)
        for p in spots:
            c.circle(p, 0.055, fill=LIGHT, color="none", width=0)
        c.text((x + S - 0.3, y + S - 0.24), str(n), pos="center", color=HEAVY, size="footnotesize")
    y = -3 * S - 0.3
    c.segment((0, y), (S, y), width=1.2)
    c.text((S / 2, y - 0.1), "10 nm", pos="below", gap=2)
    x = 4 * S + 0.7
    c.text((x, 0.6), "one cube:", pos="right", gap=0)
    c.label((x, -0.1), r"24 \pm 5\ \text{molecules}", pos="right", gap=0, color=HEAVY)
    c.text((x, -1.8), "all 16 cubes, expected:", pos="right", gap=0)
    c.label((x, -2.5), r"389 \pm 20\ \text{molecules}", pos="right", gap=0, color=HEAVY)
    c.text((x, -3.6), "all 16 cubes, here:", pos="right", gap=0)
    c.text((x, -4.3), f"{sum(COUNTS)} molecules", pos="right", gap=0, color=HEAVY)
