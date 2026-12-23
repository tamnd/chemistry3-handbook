"""A1, Chapter 2, fig:sep-places. A grain with ten own units inside and ten added ones outside, and the same grain after an hour in a weak acid."""

import math

import numpy as np
from _a1_02 import STRUT, WATER, box, dot, go, grain, page

from chb.figlib import FULL, figure

H = 2.75
OWN, ADDED, OUT = 10, 10, 4


@figure("a1-02-problem-two-places", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: a large grain with ten full dots inside and ten rings on its outside. Right, after one hour in the weak acid: the grain still holds six full dots and has no rings. In the "
            "liquid around it swim ten rings and four full dots.")
def places(c):
    page(c, FULL, H)
    spots = [(0, 0), (0.55, 0.15), (-0.55, 0.12), (0.12, 0.6), (-0.1, -0.6), (0.6, -0.5), (-0.6, -0.5), (-0.55, 0.75), (0.72, 0.75), (1.12, 0.1)]
    assert len(spots) == OWN
    x, y, r = 3.0, 3.35, 1.7
    grain(c, x, y, r, np.random.default_rng(9), width=1.2)
    for u, v in spots:
        dot(c, x + u, y + v, r=0.12)
    for k in range(ADDED):
        t = 2 * math.pi * k / ADDED
        dot(c, x + 1.84 * math.cos(t), y + 1.84 * math.sin(t), r=0.12, ring=True)
    go(c, (5.25, y), (6.75, y))
    c.text((6.0, y + 0.35), STRUT + "one hour", color="mutedtext")
    box(c, 7.1, 1.05, 13.1, 5.65, fill=WATER, color="#5B86B8", width=1.0)
    x = 10.1
    grain(c, x, y, r, np.random.default_rng(9), width=1.2)
    for u, v in spots[:OWN - OUT]:
        dot(c, x + u, y + v, r=0.12)
    free = [(-2.6, 1.8), (-2.55, 0.7), (-2.5, -0.55), (-2.6, -1.75), (-1.75, -1.6), (2.55, 1.75), (2.5, 0.6), (2.6, -0.5), (2.5, -1.7), (1.65, 1.75)]
    own = [(-1.75, 1.65), (1.75, -1.65), (-2.15, 0.1), (2.1, 0.05)]
    assert len(free) == ADDED and len(own) == OUT
    for u, v in free:
        dot(c, x + u, y + v, r=0.12, ring=True)
    for u, v in own:
        dot(c, x + u, y + v, r=0.12)
    c.text((3.0, 0.55), STRUT + "the grain with its addition", color="mutedtext")
    c.text((10.1, 0.55), STRUT + "after one hour in a weak acid", color="mutedtext")
