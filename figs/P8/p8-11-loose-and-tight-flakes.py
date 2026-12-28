"""P8, Chapter 11, fig:dlv-loose-and-tight. A loose lump and a dense lump with the same number of grains"""

import math
import random

from _p8_11 import GRAIN, grains, page, words

from chb.figlib import figure

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def lump(hold, many, seed):
    """Grains on a square net. Each one walks in from outside, and a touch holds with the chance `hold`."""
    rng = random.Random(seed)
    full, far = {(0, 0)}, 0.0
    while len(full) < many:
        a = rng.uniform(0, 2 * math.pi)
        x, y = round((far + 4) * math.cos(a)), round((far + 4) * math.sin(a))
        while True:
            if any((x + u, y + v) in full for u, v in STEPS) and rng.random() < hold:
                full.add((x, y))
                far = max(far, math.hypot(x, y))
                break
            u, v = rng.choice(STEPS)
            if (x + u, y + v) not in full:
                x, y = x + u, y + v
            if math.hypot(x, y) > 2 * far + 12:
                break
    return sorted(full)


@figure("p8-11-loose-and-tight-flakes", size=(5.3, 2.9), kind="particles",
     alt="Two simulated lumps with 220 grains each. The left one, where every touch holds, has long thin arms with much water between them. The right one, where one touch in a hundred holds, is a round and dense patch with a rough rim.")
def loose_and_tight_flakes(c):
    page(c, 5.3, 2.9)
    s = 0.155
    for x, hold, seed, t in ((3.6, 1.0, 5, "every touch holds"), (10.2, 0.01, 6, "one touch in a hundred holds")):
        P = lump(hold, 220, seed)
        mx = (min(a for a, _ in P) + max(a for a, _ in P)) / 2
        my = (min(b for _, b in P) + max(b for _, b in P)) / 2
        grains(c, [(x + s * (a - mx), 3.95 + s * (b - my)) for a, b in P], s / 2, GRAIN, 0.35, 0.5)
        words(c, x, 0.5, t)
