"""F2, Chapter 7, fig:cry-melt-or-dissolve. The same crystal of 20 particles, melted and dissolved. Seen in two dimensions."""

import math
import random

from _f2_07 import WATER
from _f2_07_clean import PRODUCT

from chb.figlib import FULL, figure

R, W = 0.42, 0.2                         # a particle of the solid, and one of the water; not to scale
WIDE_BOX, HIGH_BOX = 7.4, 5.6


def crystal():
    return [(1.7 + 0.88 * i + 0.44 * (j % 2), 0.45 + 0.77 * j) for j in range(4) for i in range(5)]


def scatter(n, r, taken, high, seed, gap):
    """n places in the box that keep a distance from each other and from the places taken."""
    rnd, put = random.Random(seed), []
    for _ in range(200000):
        if len(put) == n:
            return put
        p = (rnd.uniform(r + 0.05, WIDE_BOX - r - 0.05), rnd.uniform(r + 0.05, high))
        if all(math.dist(p, q) > r + s + 0.03 for q, s in taken) and all(math.dist(p, q) > gap for q in put):
            put.append(p)
    raise AssertionError("no place left")


def melt(high, seed=5):
    """The particles of the crystal without their order: thrown in at random, and then pushed apart until none overlap."""
    rnd = random.Random(seed)
    put = [[rnd.uniform(R, WIDE_BOX - R), rnd.uniform(R, high)] for _ in range(20)]
    for _ in range(5000):
        for i, p in enumerate(put):
            for q in put[i + 1:]:
                d = math.dist(p, q) or 1e-6
                if d < 2 * R + 0.03:
                    s = (2 * R + 0.035 - d) / 2 / d
                    dx, dy = (p[0] - q[0]) * s, (p[1] - q[1]) * s
                    p[0], p[1], q[0], q[1] = p[0] + dx, p[1] + dy, q[0] - dx, q[1] - dy
            p[0], p[1] = min(max(p[0], R + 0.06), WIDE_BOX - R - 0.06), min(max(p[1], R + 0.06), high)
    assert all(math.dist(p, q) > 2 * R for i, p in enumerate(put) for q in put[i + 1:])
    return put


def draw(c, x, particles, level):
    """A box with its left corner at x. The large ones are the solid, the small ones the water."""
    c.path([(x, HIGH_BOX), (x, 0), (x + WIDE_BOX, 0), (x + WIDE_BOX, HIGH_BOX)], width=1.2)
    if level:
        c.segment((x + 0.05, level), (x + WIDE_BOX - 0.05, level), color="muted", width=0.7)
    for (u, v), kind in particles:
        c.circle((x + u, v), R if kind == "s" else W, fill=PRODUCT if kind == "s" else WATER, color=None)


@figure("f2-07-melt-or-dissolve", size=(FULL, 2.2), panels=2, kind="particles",
        alt="Two pairs of boxes. Left, melts: twenty large particles in a tidy block, and after an arrow the same twenty lie close together without order, with nothing between them. "
            "Right, dissolves: the same block under small particles of water, and after an arrow the twenty large ones are spread among the small ones.")
def both(a, b):
    for c in (a, b):
        c.view(-0.3, 18.1, -0.4, 8.4)
        c.arrow((7.9, 2.6), (9.9, 2.6), width=1.4)
    lattice = crystal()
    draw(a, 0, [(p, "s") for p in lattice], 0)
    draw(a, 10.4, [(p, "s") for p in melt(2.45)], 0)
    draw(b, 0, [(p, "s") for p in lattice] + [(p, "w") for p in scatter(46, W, [(q, R) for q in lattice], 4.6, 3, 2 * W + 0.04)], 4.85)
    spread = scatter(20, R, [], 4.4, 9, 2.25 * R)
    draw(b, 10.4, [(p, "s") for p in spread] + [(p, "w") for p in scatter(46, W, [(q, R) for q in spread], 4.6, 3, 2 * W + 0.04)], 4.85)
    a.text((8.9, 7.5), "melts: it needs heat", gap=0)
    b.text((8.9, 7.5), "dissolves: it needs water", gap=0)
