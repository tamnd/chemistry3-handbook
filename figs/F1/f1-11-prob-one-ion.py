"""F1, Chapter 11, fig:cha-prob-one-ion. Twenty-four looks at a cube with one free ion on average."""

import random

from _f1_11 import HEAVY, LIGHT
from _f1_11b import draw

from chb.figlib import FULL, figure, tint

SEED = 1
_RNG = random.Random(SEED)
LOOKS = [draw(_RNG, 1.0) for _ in range(24)]
S, STEP = 1.2, 1.5


@figure("f1-11-prob-one-ion", size=(FULL, 1.6), kind="particles",
        alt="Two rows of twelve small squares, each a look at the same cube. The free ions in them are " + ", ".join(map(str, LOOKS)) + ".")
def prob_one_ion(c):
    assert 6 <= LOOKS.count(0) <= 12 and 17 <= sum(LOOKS) <= 31
    rng = random.Random(8)
    for i, n in enumerate(LOOKS):
        x, y = STEP * (i % 12), -STEP * (i // 12)
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=tint(LIGHT, 0.9), color="muted", width=0.8)
        spots = []
        while len(spots) < n:
            p = (x + rng.uniform(0.2, S - 0.2), y + rng.uniform(0.2, S - 0.2))
            if all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > 0.32 for q in spots):
                spots.append(p)
        for p in spots:
            c.circle(p, 0.11, fill=HEAVY, color="none", width=0)
