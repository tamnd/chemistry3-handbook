"""F7, Chapter 5, fig:mtx-z-by-itself. The six matrices for x, y and z of ammonia as coloured boxes, with the two blocks framed."""

import numpy as np
from _f7 import RIGHT, page
from _f7_05 import DARK, SIX, TEX, THREE, colour, frame, tiles

from chb.figlib import FULL, figure


@figure("f7-05-z-stays-by-itself", size=(FULL, 1.45), kind="drawing",
        alt="Six squares of 3 by 3 coloured boxes for the six moves of ammonia. In each of them the first two rows and columns form a dark frame, and the last box below on the right has a green frame and is 1. The other four boxes are empty in all six squares.")
def by_itself(c):
    page(c, FULL, 1.45)
    for k, name in enumerate(SIX):
        x, m = 1.3 + 2.2 * k, THREE[name]
        corner = tiles(c, (x, 1.4), m, 0.52, heads=("x", "y", "z"))
        frame(c, corner, 0.52, 0, 0, 2, color=DARK, width=2.0)
        frame(c, corner, 0.52, 2, 2, 1, color=RIGHT, width=2.2)
        c.label((x, 3.05), TEX[name], pos="center", color=colour(name))
        assert m[2, 2] == 1 and np.allclose(m[2, :2], 0) and np.allclose(m[:2, 2], 0)
