"""P6, Chapter 9, fig:lef-glass. The same number of particles as a crystal and as a glass."""

import cmath

from _p6_09 import FULL, GREY, SMALL, STORE, WAY, page, random, rect, sqrt, tint, words
from chb.figlib import figure

W, H, D, CLOSE, RADIUS = 5.4, 4.05, 0.675, 0.64, 0.265                      # the box and the distance of two neighbours in the crystal


def crystal():
    h = D * sqrt(3) / 2
    return [(D * (j + 0.25 + 0.5 * (i % 2)), h * (i + 0.5)) for i in range(7) for j in range(8)]


def push_apart(p, steps):
    """Discs that lie too close push each other away, and the walls push too."""
    for _ in range(steps):
        push = [[0.0, 0.0] for _ in p]
        for i in range(len(p)):
            for j in range(i):
                dx, dy = p[i][0] - p[j][0], p[i][1] - p[j][1]
                r = sqrt(dx * dx + dy * dy) + 1e-9
                if r < CLOSE:
                    k = 0.3 * (CLOSE - r) / r
                    push[i][0] += k * dx
                    push[i][1] += k * dy
                    push[j][0] -= k * dx
                    push[j][1] -= k * dy
        p = [[min(max(a + u, 0.05), W - 0.05), min(max(b + v, 0.05), H - 0.05)] for (a, b), (u, v) in zip(p, push)]
    return p


def order(p):
    """1 for a net of triangles and near 0 without order: how well the neighbours of a particle stand at steps of 60 degrees."""
    total = 0.0
    for i, a in enumerate(p):
        near = [(b[0] - a[0], b[1] - a[1]) for j, b in enumerate(p) if j != i and sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) < 1.35 * D]
        w = sum(cmath.exp(6j * cmath.phase(complex(*v))) for v in near) if near else 0
        total += abs(w) / max(1, len(near))
    return total / len(p)


def glass(n):
    """Of some sheets that start at random, the one with the least order."""
    lot = []
    for seed in range(60):
        rnd = random.Random(seed)
        lot.append(push_apart([[rnd.uniform(0, W), rnd.uniform(0, H)] for _ in range(n)], 150))
    best = min(lot, key=order)
    assert order(best) < 0.6 and order(crystal()) > 0.95
    assert min(sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) for i, a in enumerate(best) for b in best[:i]) > 2 * RADIUS
    return best


@figure("p6-09-glass-and-crystal", size=(FULL, 2.45), kind="particles",
        alt="Two boxes with 56 equal discs each. Left, a crystal: the discs stand in straight rows. Right, a glass: the discs are as close "
            "together, but without rows and without a pattern.")
def f(c):
    page(c, FULL, 2.45)
    left = crystal()
    for x, s, lot in ((0.75, "crystal: known places", left), (7.3, "glass: no net", glass(len(left)))):
        rect(c, x - 0.28, 0.75, x + W + 0.28, 0.75 + H + 0.55, color=STORE, width=1.0)
        for u, v in lot:
            c.circle((x + u, 1.02 + v), RADIUS, color=WAY, fill=tint(WAY, 0.7), width=0.9)
        words(c, x + W / 2, 5.7, s, color=STORE)
    words(c, 6.73, 0.35, "both boxes have 56 particles", size=SMALL, color=GREY)
