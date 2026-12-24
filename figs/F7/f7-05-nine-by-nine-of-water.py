"""F7, Chapter 5, fig:mtx-nine-by-nine. The half turn of water on nine arrows, as nine small squares."""

import numpy as np
from _f7 import page
from _f7_05 import BELOW, DARK, ONE, WATER, frame, matrix, square, tiles

from chb.figlib import FULL, figure

GO = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])                                # O stays, the hydrogen atoms are exchanged


@figure("f7-05-nine-by-nine-of-water", size=(FULL, 2.6), kind="drawing",
        alt="A square of 9 by 9 boxes, cut into nine small squares with the heads O, H1 and H2. Only three small squares have filled boxes: column O at row O, column H1 at row H2 and column H2 at row H1. In each of them the diagonal is below zero, below zero, 1. Beside it one small square is shown large: minus 1, minus 1, 1 on the diagonal.")
def water_nine(c):
    page(c, FULL, 2.6)
    m = np.kron(GO, WATER["C2"])
    assert np.trace(m) == -1 and (m != 0).sum() == 9
    names = (r"\mathrm{O}", r"\mathrm{H}_1", r"\mathrm{H}_2")
    corner = tiles(c, (4.0, 2.95), m, 0.56, blocks=3, heads=names, side=names)
    for i, j in ((0, 0), (3, 6), (6, 3)):
        frame(c, corner, 0.56, i, j, 3, width=2.0, color="ink")
    c.segment((6.65, 2.95), (8.7, 3.3), color="muted", width=0.8)
    matrix(c, (10.2, 3.4), WATER["C2"], cell=(0.85, 0.75), heads=("x", "y", "z"), side=())
    for k, (fill, words) in enumerate(((ONE, "1"), ("white", "0"), (BELOW, "-1"))):
        x = 8.6 + 1.4 * k
        square(c, (x, 0.7), (x + 0.38, 1.08), color=DARK, fill=fill, width=0.7)
        c.label((x + 0.55, 0.89), words, pos="right", gap=0, size="small")
