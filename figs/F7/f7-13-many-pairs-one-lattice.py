"""F7, Chapter 13, fig:wlp-many-pairs. One lattice and three boxes with the same area."""

import numpy as np
from _f7_13 import STEP, TILE_A, TILE_B, dots, page

from chb.figlib import FULL, figure


@figure("f7-13-many-pairs-one-lattice", size=(FULL, 2.0), kind="drawing",
        alt="One lattice of points with three boxes of different shape. Each box is made of two steps, and each has the area 1.")
def f(c):
    page(c, FULL, 2.0)
    A = 0.86 * np.array([[1.0, 0.36], [0.0, 0.92]])
    box, o = (0.2, 0.7, 13.26, 4.95), np.array((0.72, 0.98))
    for at, p, q, fill in (((0, 1), (1, 0), (0, 1), TILE_A), ((4, 1), (1, 1), (0, 1), TILE_B), ((8, 1), (2, 1), (1, 1), "#D5E8D4")):
        s, u, v = (A @ np.array(n) for n in (at, p, q))
        c.path([tuple(o + s), tuple(o + s + u), tuple(o + s + u + v), tuple(o + s + v)], closed=True, color=None, fill=fill)
        assert abs(p[0] * q[1] - p[1] * q[0]) == 1
        for w in (u, v):
            c.arrow(tuple(o + s), tuple(o + s + w), color=STEP, width=2.0)
    dots(c, A, box, o)
    for x, words in ((2.3, "1, 0  and  0, 1"), (6.4, "1, 1  and  0, 1"), (10.8, "2, 1  and  1, 1")):
        c.text((x, 0.3), words, size="small")
