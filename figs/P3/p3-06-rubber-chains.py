"""P3, Chapter 6, fig:gib-rubber-chains. Chains of one length between fixed knots, coiled and stretched."""

import itertools
import math
import random

from _p3_06 import BIG, MATTER, STOCK, WORK, dot, page, say, tint

from chb.figlib import FULL, figure

H = 2.7
LONG = 3.3                                                           # cm of chain between two knots


def chain(p, q, seed):
    """A smooth random way from p to q with the length LONG."""
    rnd = random.Random(seed)
    n = 120
    waves = [(k, rnd.uniform(-1, 1) / k ** 0.6, rnd.uniform(-1, 1) / k ** 0.6) for k in range(1, 9)]

    def way(a):
        return [(p[0] + (q[0] - p[0]) * i / n + a * sum(u * math.sin(math.pi * k * i / n) for k, u, _ in waves),
                 p[1] + (q[1] - p[1]) * i / n + a * sum(v * math.sin(math.pi * k * i / n) for k, _, v in waves)) for i in range(n + 1)]

    long = lambda pts: sum(math.dist(a, b) for a, b in itertools.pairwise(pts))
    lo, hi = 0.0, 3.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if long(way(mid)) < LONG else (lo, mid)
    assert abs(long(way(lo)) - LONG) < 1e-3
    return way(lo)


@figure("p3-06-rubber-chains", size=(FULL, H), kind="particles",
        alt="Left: seven wavy chains between knots that are close together, coiled in all directions. Right: the same chains between knots that are far apart, nearly straight and side by side. Two arrows pull at the ends.")
def coils(c):
    page(c, FULL, H)
    for x0, wide, high, words, note in ((0.7, 1.75, 1.5, "no pull: coiled", "many shapes"), (6.0, 2.75, 0.95, "stretched", "few shapes")):
        w = 2 * wide
        knots = [(x0 + 0.45 + wide * i, 1.9 + high * (j + 0.5 * (i % 2)) + (0.35 if x0 > 1 else 0)) for i in range(3) for j in range(3)]
        c.rounded_rect(x0, 1.2, x0 + w + 0.9, 5.9, 0.25, color=MATTER, width=0.9, fill=tint(MATTER, 0.93))
        pairs = [(0, 3), (3, 6), (1, 4), (4, 7), (2, 5), (5, 8)]
        for n, (i, j) in enumerate(pairs):
            c.path(chain(knots[i], knots[j], 7 * n + 3), color=(MATTER, WORK, "#0E7490")[n % 3], width=1.2)
        for k in knots:
            dot(c, k, STOCK, 0.1)
        say(c, x0 + w / 2 + 0.45, 6.4, words)
        say(c, x0 + w / 2 + 0.45, 0.6, note, "mutedtext")
        if x0 > 1:
            c.arrow((x0 + w + 0.95, 3.5), (x0 + w + 1.4, 3.5), color=WORK, width=2.0)
            c.arrow((x0 - 0.05, 3.5), (x0 - 0.9, 3.5), color=WORK, width=2.0)
            assert x0 + w + 1.4 < BIG
