"""S1, Chapter 9, fig:grn-one-pebble-many-pebbles. One pebble rolls, ten pebbles roll, and a bucket of pebbles pours."""

import math
import random

import numpy as np
from _s1 import INK, MATERIALS, Art, page, strip, thing
from _s1_09 import arm, pebble

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-one-pebble-many-pebbles", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures. One: a single round pebble rolls down a small slope. Two: ten pebbles roll down the slope. Three: pebbles pour out of a "
            "bucket and make a heap.")
def one_pebble_many_pebbles(c):
    page(c, FULL, 2.6)
    b = strip(c, 3, FULL, 2.6)
    for k in (0, 1):
        x0, y0, x1, _ = b[k]
        a = Art(c)
        a.shape(np.array([(x0 + 0.25, 3.9), (x1 - 0.5, 1.0), (x0 + 0.25, 1.0)]), MATERIALS["wood"][0], MATERIALS["wood"][1], 1.4)
        a.stroke([(x0 + 0.25, 0.98), (x1 - 0.2, 0.98)], "#C9B08A", 1.4, soft=False)
        u = np.array((3.55, -2.9)) / math.hypot(3.55, 2.9)
        n = np.array((-u[1], u[0]))
        foot = np.array((x0 + 0.25, 3.9))
        places = [(1.9, 0.3)] if k == 0 else [(0.55, 0.28), (1.15, 0.28), (1.75, 0.28), (2.35, 0.28), (2.95, 0.28), (3.5, 0.28), (1.45, 0.78), (2.05, 0.78), (2.65, 0.78), (2.35, 1.25)]
        for i, (s, h) in enumerate(places):
            pebble(a, foot + s * u + h * n, 0.31, seed=i + 2)
        a.stroke([foot + 2.5 * u + 0.45 * n, foot + 3.1 * u + 0.45 * n] if k == 0 else [foot + 3.0 * u + 1.35 * n, foot + 3.6 * u + 1.35 * n], INK, 2.2, soft=False)
        q = foot + (3.1 if k == 0 else 3.6) * u + (0.45 if k == 0 else 1.35) * n
        a.shape([q + 0.2 * u, q + 0.16 * n, q - 0.16 * n], INK, None)
    x0, y0, x1, y1 = b[2]
    x = x0 + 1.7
    a, rng = Art(c), random.Random(8)
    a.stroke([(x0 + 0.2, 0.98), (x1 - 0.2, 0.98)], "#C9B08A", 1.4, soft=False)
    for row in range(4):
        for i in range(6 - 2 * row + (row > 0)):
            m = 6 - 2 * row + (row > 0)
            pebble(a, (x + 0.42 * (i - (m - 1) / 2) + rng.uniform(-0.04, 0.04), 1.2 + 0.33 * row), 0.25, seed=row * 9 + i)
    for i, (dx, y) in enumerate(((0.05, 2.75), (-0.12, 3.15), (0.12, 3.5), (0.1, 3.95), (0.35, 4.2))):
        pebble(a, (x + dx, y), 0.24, seed=40 + i)
    q = Art(c, (0, 0), 1.15, turn=112)
    q.at = (x + 0.35, 4.4) - q.T((0.86, 1.45))[0]
    q = Art(c, (x + 2.05, 4.0), 1.15, turn=112)
    thing(q, "bucket", "plastic")
    for i, (u, v) in enumerate(((0.05, 1.4), (0.42, 1.45), (0.66, 1.52), (0.3, 1.62), (0.6, 1.78))):
        pebble(a, q.T((u, v))[0], 0.24, seed=60 + i)
    arm(c, b[2], (x1 + 0.7, y1 - 1.2), q.T((-0.55, 0.25))[0])
