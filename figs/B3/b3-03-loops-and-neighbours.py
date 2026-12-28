"""B3, Chapter 3, fig:pkg-loops. A loop of beads with a ring at its foot, and an invented map of contacts with three pieces and the dark square of the loop."""

import math

from _b3 import DNA, PHOSPHORUS, PROTEIN, page, tint
from _b3_01 import lines, panel, words
from chb.figlib import FULL, figure

N, PIECES, FEET = 24, ((0, 7), (8, 16), (17, 23)), (8, 16)


def touch(i, j):
    """How often the places i and j touch, from 0 to 1; invented."""
    d = abs(i - j)
    same = any(a <= i <= b and a <= j <= b for a, b in PIECES)
    v = 1 / (1 + d) ** (0.35 if same else 0.95)
    return 0.95 if sorted((i, j)) == list(FEET) else v


@figure("b3-03-loops-and-neighbours", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Left: a thread with beads comes from the left, makes a round loop and goes on to the right. At the foot of the loop the two sides lie side by side inside a ring of protein. Right: a square map with a dark diagonal, three darker triangles along it and one dark square away from the diagonal, where the two feet of the loop meet.")
def loops(c):
    page(c, FULL, 2.75)
    panel(c, 0.1, 0.1, 6.65, 6.9)
    x, y, r = 3.4, 4.15, 1.75
    a = [math.radians(-90 - 8 + 0 - k * (360 - 16) / 60) for k in range(61)]
    ring = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    left = [(0.45 + 2.62 * u, 1.05 + 0.18 * math.sin(5 * u) + 0.62 * u ** 3) for u in (k / 24 for k in range(25))]
    right = [(6.3 - 2.62 * u, 1.05 + 0.18 * math.sin(5 * u) + 0.62 * u ** 3) for u in (k / 24 for k in range(24, -1, -1))]
    way = [*left, (x - 0.24, 2.05), *ring, (x + 0.24, 2.05), *right]
    c.path(way, color=DNA, width=1.8)
    gone, last, k = 0.0, way[0], 0
    for p in way[1:]:
        gone += math.dist(p, last)
        last = p
        if gone > 0.42 * (k + 1):
            k += 1
            if not 1.45 < p[1] < 2.5 or abs(p[0] - x) > 0.6:
                c.circle(p, 0.15, fill=tint(PROTEIN, 0.6), color=PROTEIN, width=0.8)
    oval = [(x + 0.62 * math.cos(math.radians(t)), 2.0 + 0.2 * math.sin(math.radians(t))) for t in range(0, 361, 10)]
    c.path(oval, color=PHOSPHORUS, width=3.2)
    for s in (1, -1):                            # the thread passes in front of the far side of the ring and behind the near one
        c.segment((x + s * 0.22, 2.1), (x + s * 0.22, 2.36), color=DNA, width=1.8)
    words(c, x + 0.8, 2.05, "ring of protein", "right", PHOSPHORUS)
    words(c, x, 4.15, "a loop")
    words(c, x - 0.75, 2.05, "foot", "left")
    side, x0, y1 = 0.232, 7.45, 6.55
    for i in range(N):
        for j in range(N):
            u, v = x0 + side * i, y1 - side * j
            c.polygon([(u, v), (u + side, v), (u + side, v - side), (u, v - side)], fill=tint(PHOSPHORUS, 0.97 * (1 - touch(i, j) ** 1.25)), color=None)
    e = N * side
    c.polygon([(x0, y1), (x0 + e, y1), (x0 + e, y1 - e), (x0, y1 - e)], color="ink", width=0.9)
    for i, j in (FEET, FEET[::-1]):
        c.circle((x0 + side * (i + 0.5), y1 - side * (j + 0.5)), 0.24, color="ink", width=1.2)
    words(c, x0 + e / 2, y1 - e - 0.35, "place on the thread; circles: the two feet")
