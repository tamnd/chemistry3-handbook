"""F7, Chapter 8, fig:wig-empty-blocks. The half turn as nine by nine boxes: only the small square of the oxygen atom is on the diagonal."""

import numpy as np
from _f7 import SAME, page
from _f7_05 import WATER as MOVES
from _f7_05 import frame, tiles
from _f7_08 import RIGHT, WATER, big, matrix, tint

from chb.figlib import FULL, figure


@figure("f7-08-big-matrix-with-empty-blocks", size=(FULL, 2.55), kind="drawing",
        alt="A square of nine by nine boxes, cut into nine small squares with the heads O, H1 and H2. The small square O at O is on the diagonal, has a green frame and three filled boxes. The two filled squares of the hydrogen atoms are beside the diagonal and pale. The squares H1 at H1 and H2 at H2 on the diagonal are empty. Beside it stands the small square of the oxygen atom with the numbers minus 1, minus 1 and 1, and the sum minus 1.")
def empty_blocks(c):
    page(c, FULL, 2.55)
    m = big(WATER, MOVES["C2"])
    names = (r"\mathrm{O}", r"\mathrm{H1}", r"\mathrm{H2}")
    corner = tiles(c, (3.9, 2.9), m, 0.55, blocks=3, heads=names, side=names, only=lambda i, j: i // 3 == j // 3)
    x, y = corner
    for i, j in np.argwhere(np.abs(m) > 0.5):
        if i // 3 != j // 3:
            c.circle((x + (j + 0.5) * 0.55, y - (i + 0.5) * 0.55), 0.13, color="muted", fill=tint(SAME, 0.6), width=0.8)
    frame(c, corner, 0.55, 0, 0, 3, color=RIGHT, width=2.2)
    for k in (3, 6):
        frame(c, corner, 0.55, k, k, 3, color="ink", width=1.4, dash="dashed")
        c.text((x + (k + 1.5) * 0.55, y - (k + 1.5) * 0.55), "empty", size="small")
    c.segment((6.6, 3.6), (8.5, 3.6), color="muted", width=0.8)
    matrix(c, (10.2, 3.6), MOVES["C2"], cell=(0.85, 0.7), heads=("x", "y", "z"), shade=lambda i, j: tint(RIGHT, 0.8) if i == j else None)
    c.label((10.2, 1.5), "-1 - 1 + 1 = -1", pos="center")
    assert round(np.trace(m)) == -1
