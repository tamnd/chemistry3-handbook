"""F7, Chapter 5, fig:mtx-new-axes. The six matrices of the atoms in the old and in the new directions."""

import numpy as np
from _f7 import RIGHT, page
from _f7_05 import APART, ATOM, DARK, SIX, TEX, colour, frame, tiles

from chb.figlib import FULL, figure


@figure("f7-05-new-axes-make-blocks", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of six squares with 3 by 3 coloured boxes. Above, the six matrices of the three atoms, each with three filled boxes in changing places. Below, the same moves in the new directions: the upper left box is always 1 and has a green frame, the four boxes beside and below it are always empty, and the last two rows and columns form a dark frame.")
def blocks(c):
    page(c, FULL, 2.3)
    c.text((0.95, 3.85), "old", size="small")
    c.text((0.95, 1.3), "new", size="small")
    for k, name in enumerate(SIX):
        x = 2.5 + 1.98 * k
        c.label((x, 5.3), TEX[name], pos="center", color=colour(name))
        tiles(c, (x, 3.85), ATOM[name], 0.5)
        corner = tiles(c, (x, 1.3), APART[name], 0.5)
        frame(c, corner, 0.5, 0, 0, 1, color=RIGHT, width=2.2)
        frame(c, corner, 0.5, 1, 1, 2, color=DARK, width=2.0)
        assert abs(np.trace(ATOM[name]) - np.trace(APART[name])) < 1e-9
        c.arrow((x, 2.92), (x, 2.3), color="muted", width=1.0)
