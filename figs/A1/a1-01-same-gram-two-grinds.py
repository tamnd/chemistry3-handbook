"""A1, Chapter 1, fig:qst-two-grinds. The same share of dark material in large and in small grains, with a spoon on each. Simulated."""

import math

import numpy as np
from _a1 import STRUT, page
from _a1_01 import ANALYTE, EDGE, GRAIN, grain

from chb.figlib import FULL, figure

SHARE = 1 / 24                           # one part in 24 is dark, on both sides
SIDE, NX, RING = 4.8, 12, 0.86
COARSE, FINE = 12, 60                    # grains along one side; a fine one has a fifth of the width


def field(n, seed):
    rng = np.random.default_rng(seed)
    bad = np.zeros(n * n, bool)
    bad[rng.choice(n * n, round(SHARE * n * n), replace=False)] = True
    return bad.reshape(n, n)


LEFT, RIGHT_ = field(COARSE, 4), field(FINE, 7)
SPOTS = ((1.25, 3.4), (3.3, 2.45), (1.6, 1.2))


def inside(bad, n, x, y):
    s = SIDE / n
    hit = [bad[i, j] for i in range(n) for j in range(n) if math.hypot((i + 0.5) * s - x, (j + 0.5) * s - y) < RING]
    return sum(hit), len(hit)


COUNT = [inside(LEFT, COARSE, *p) for p in SPOTS], [inside(RIGHT_, FINE, *p) for p in SPOTS]
assert {a for a, _ in COUNT[0]} <= {0, 1} and min(a for a, _ in COUNT[0]) == 0, COUNT
assert all(0.5 * SHARE < a / b < 1.6 * SHARE for a, b in COUNT[1]), COUNT


@figure("a1-01-same-gram-two-grinds", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Two squares with the same share of blue material, one part in 24. On the left it sits in a few large grains, on the right in many small ones. Three "
            "rings, the spoons, lie on each square. On the left they have " + ", ".join(f"{100 * a / b:.0f}" for a, b in COUNT[0]) + " percent of blue, "
            "on the right " + ", ".join(f"{100 * a / b:.0f}" for a, b in COUNT[1]) + " percent.")
def grinds(c):
    page(c, FULL, 2.45)
    for bad, n, x0, name, counts in ((LEFT, COARSE, 0.9, "whole kernels", COUNT[0]), (RIGHT_, FINE, 7.75, "after the mill", COUNT[1])):
        y0, s = 1.25, SIDE / n
        c.polygon([(x0, y0), (x0 + SIDE, y0), (x0 + SIDE, y0 + SIDE), (x0, y0 + SIDE)], fill=GRAIN if n == FINE else "#FBF6E6", color=EDGE, width=0.6)
        for i in range(n):
            for j in range(n):
                x, y = x0 + (i + 0.5) * s, y0 + (j + 0.5) * s
                if n == COARSE:
                    grain(c, x, y, 0.47 * s, bad[i, j])
                elif bad[i, j]:
                    c.polygon([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], fill=ANALYTE, color=None)
        for k, (x, y) in enumerate(SPOTS):
            c.circle((x0 + x, y0 + y), RING, n=60, color="#BE123C", width=2.0)
            c.circle((x0 + x + 0.62, y0 + y + 0.62), 0.25, n=30, fill="white", color="#BE123C", width=1.0)
            c.text((x0 + x + 0.62, y0 + y + 0.62), STRUT + str(k + 1), color="#BE123C")
        c.text((x0 + SIDE / 2, 0.85), STRUT + name)
        c.text((x0 + SIDE / 2, 0.35), STRUT + "blue in the spoons: " + ", ".join(f"{100 * a / b:.0f}" for a, b in counts) + " \\%", color="mutedtext")
