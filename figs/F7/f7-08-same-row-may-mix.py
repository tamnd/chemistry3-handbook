"""F7, Chapter 8, fig:wig-may-mix. Three pairs of patterns in the row A1 of water: each pair is allowed by symmetry."""

import math

import numpy as np
from _f7 import page
from _f7_08 import MASS, MODES, WATER, big, mirror, pattern, turn

from chb.figlib import FULL, figure


@figure("f7-08-same-row-may-mix", size=(FULL, 2.8), kind="drawing",
        alt="Six molecules of water in three columns and two rows. In each of them the left side does what the right side does. In the first column the upper pattern is a bend and the lower one a stretch. In the second and in the third column the arrows of the hydrogen atoms point other ways: each pattern has some bend and some stretch.")
def mix(c):
    page(c, FULL, 2.8)
    m = np.array([MASS[s] for s in "OHH"])[:, None] ** 0.5
    bend, stretch = (MODES["water"][k].arrows * m for k in (0, 1))
    bend, stretch = bend / np.linalg.norm(bend), stretch / np.linalg.norm(stretch)
    assert abs((bend * stretch).sum()) < 1e-6
    for x, deg in ((2.2, 0), (6.7, 30), (11.2, 60)):
        a = math.radians(deg)
        for y, u in ((5.5, math.cos(a) * bend + math.sin(a) * stretch), (2.35, math.cos(a) * stretch - math.sin(a) * bend)):
            u = u / m
            for q in (turn(2), mirror((0, 1, 0)), mirror((1, 0, 0))):
                assert np.allclose(big(WATER, q) @ u.ravel(), u.ravel(), atol=1e-6)
            pattern(c, "water", 0, (x, y), 1.2, 0.72, arrows=u / np.linalg.norm(u, axis=1).max(), size=1.15, width=1.9)
    for x in (4.45, 8.95):
        c.segment((x, 0.5), (x, 6.6), color="light", width=0.9)
    for k, words in enumerate(("one pair", "another pair", "a third pair")):
        c.text((2.2 + 4.5 * k, 0.4), words, size="small", tick=True)
