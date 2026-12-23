"""P3, Chapter 5, fig:low-cold-atoms. A row of atoms that shakes in waves, warm and cold."""

import math
import random

from _p3_05 import HEAT, STEEL, WORK, ball, page, words

from chb.figlib import FULL, figure

N, X0, STEP = 25, 1.0, 0.475


def row(c, y, waves, amp, seed, colour):
    """Atoms moved up and down by a sum of standing waves. A wave k has k half waves in the row."""
    rng = random.Random(seed)
    parts = [(k, rng.uniform(0.6, 1.0) * rng.choice((-1, 1)) * a) for k, a in waves]
    c.segment((X0 - 0.4, y), (X0 + STEP * (N - 1) + 0.4, y), color="muted", width=0.6, dash="dotted")
    pts = []
    for i in range(N):
        h = sum(a * math.sin(math.pi * k * i / (N - 1)) for k, a in parts)
        pts.append((X0 + STEP * i, y + amp * h))
    for p, q in zip(pts, pts[1:]):
        c.segment(p, q, color=colour, width=1.2)
    for p in pts:
        ball(c, *p, 0.17, STEEL)
    return pts


@figure("p3-05-cold-atoms", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="Two rows of 25 atoms joined by lines. In the upper row, the warm one, neighbours stand at quite different heights. In the lower row, the cold one, the atoms lie on one long gentle wave and "
            "neighbours stand at nearly the same height.")
def atoms(c):
    page(c, FULL, 2.2)
    warm = row(c, 3.75, [(2, 1.0), (7, 0.7), (13, 0.7), (18, 0.7), (21, 0.6)], 0.22, 4, HEAT)
    cold = row(c, 1.35, [(2, 1.0)], 0.4, 2, WORK)

    def rough(p):
        return max(abs(a[1] - b[1]) for a, b in zip(p, p[1:]))

    assert rough(warm) > 3 * rough(cold)
    words(c, 0.6, 5.1, "warm: long and short waves", HEAT, pos="right")
    words(c, 0.6, 2.45, "cold: only long waves", WORK, pos="right")
