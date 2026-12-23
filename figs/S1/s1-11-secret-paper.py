"""S1, Chapter 11, fig:new-secret-paper. The opening: a sheet made by hand, with a small letter and half a picture of a cat in it."""

import math
import random

import numpy as np
from _s1 import CM, Art, ground, hand, inside, page, person, spline
from _s1_11 import MASH, MASH_LINE, NEWS, PRINT, cuthead

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-secret-paper", size=(FULL, 3.3), kind="story",
        alt="Mai holds a large grey sheet of paper by its edge and looks at it with wide eyes. The sheet is thick, its edge is rough, and it has lumps and "
            "threads. In it are a small printed letter and the left half of a printed cat.")
def secret_paper(c):
    page(c, FULL, 3.3)
    ground(c, 0.05, 0.05, 13.4, CM * 3.3 - 0.05, floor=0.9)
    m = person(c, "mai", (2.35, 0.5), 0.98, left=(-1.0, 1.9), right=(2.3, 3.3), mood="o", look=(1.0, -0.3))
    a, rng = Art(c), random.Random(11)
    x0, y0, x1, y1 = 4.35, 0.75, 12.9, 7.75
    n = 22
    rim = [*[(x0 + (x1 - x0) * k / n, y0) for k in range(n)], *[(x1, y0 + (y1 - y0) * k / n) for k in range(n)],
           *[(x1 - (x1 - x0) * k / n, y1) for k in range(n)], *[(x0, y1 - (y1 - y0) * k / n) for k in range(n)]]
    rim = spline([(x + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.12, 0.12)) for x, y in rim], n=4)
    a.shape(rim, MASH, None)
    for _ in range(620):                                     # threads
        x, y, t, r = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(0, math.pi), rng.uniform(0.1, 0.24)
        e = np.array([math.cos(t), math.sin(t)]) * r
        q = [np.array([x, y]) - e, np.array([x, y]) + (0.35 * e[1], -0.35 * e[0]), np.array([x, y]) + e]
        if inside(rim, q).all():
            a.stroke(q, rng.choice(("#F3F0E6", "#F3F0E6", "#BDB8A8", "#A39E8C")), 1.1)
    for _ in range(26):                                      # lumps and specks of print
        x, y, r = rng.uniform(x0 + 0.4, x1 - 0.4), rng.uniform(y0 + 0.4, y1 - 0.4), rng.uniform(0.08, 0.2)
        a.shape(spline([(x + r * rng.uniform(0.7, 1.2) * math.cos(t), y + 0.8 * r * rng.uniform(0.7, 1.2) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 7)[:-1]]),
                rng.choice(("#E6E2D6", "#CFCAB9", "#AEB1B6")), None)
    a.shape(rim, "none", MASH_LINE, 1.6)
    # half a cat on a piece that did not open
    q = Art(c, (8.55, 3.35), 2.0, turn=-9)
    cuthead(q, np.array([(-1.12, 0.0), (-0.75, -0.1), (-0.3, -0.04), (0.08, -0.08), (0.03, 0.25), (0.1, 0.55), (0.02, 0.85), (0.09, 1.2), (0.03, 1.55), (-0.4, 1.6), (-0.8, 1.55), (-1.15, 1.62), (-1.08, 1.1), (-1.16, 0.6)]))
    # the letter: a printed a
    q = Art(c, (11.15, 1.75), 0.5, turn=16)
    q.shape(np.array([(-0.7, -0.35), (0.0, -0.45), (0.75, -0.3), (0.85, 0.5), (0.7, 1.3), (-0.1, 1.38), (-0.75, 1.25), (-0.62, 0.5)]), NEWS, "#A39E8C", 1.0)
    q.c.path(q.T(spline([(0.3, 0.28), (0.0, 0.02), (-0.3, 0.12), (-0.33, 0.42), (-0.05, 0.6), (0.3, 0.55)], closed=False)), color=PRINT, width=3.4)
    q.stroke([(-0.28, 0.85), (0.02, 1.02), (0.3, 0.82), (0.31, 0.3), (0.42, 0.02)], PRINT, 3.4)
    hand(m, "mai", (2.2, 3.28))
