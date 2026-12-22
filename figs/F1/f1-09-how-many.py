"""F1, Chapter 9, fig:eig-how-many. Three matrices of the plane that keep no direction, one, and two."""

import math

import numpy as np

from _f1_09 import KEEP, OTHER

from chb.figlib import FULL, figure

C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
CASES = ((np.array([[C, -S], [S, C]]), (), "a turn by 30°: none"), (np.array([[1, 0.6], [0, 1]]), ((0, 1),), "a slant: one"),
         (np.array([[1, 0], [0, -0.6]]), ((0, 1), (90, -0.6)), "a mirror with a squeeze: two"))
for m, own, _ in CASES:
    real = [v for v in np.linalg.eigvals(m) if abs(v.imag) < 1e-9]
    assert len({round(v.real, 6) for v in real}) == len(own)


@figure("f1-09-how-many", size=(FULL, 2.1), panels=3, kind="drawing",
        alt="Three fans of arrows with their images. In the turn every arrow has moved by 30 degrees. In the slant only the level arrow "
            "stays. In the mirror with a squeeze the level arrow stays, and the upright one points down and is shorter.")
def how_many(*cs):
    r = 1.35
    for c, (m, own, words) in zip(cs, CASES, strict=True):
        c.fixed = 1.0
        c.circle((0, 0), r, color="light", width=0.8)
        for a in range(0, 360, 45):
            v = r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            mine = [f for d, f in own if a % 180 == d]
            c.arrow((0, 0), v, color="muted", width=0.7)
            c.arrow((0, 0), m @ v, color=(KEEP if mine and mine[0] > 0 else OTHER) if mine else "#B3471B", width=2.2 if mine else 1.2)
            if mine:
                assert np.allclose(m @ v, mine[0] * v)
        c.view(-1.95, 1.95, -1.5, 1.5)
        c.caption = words
