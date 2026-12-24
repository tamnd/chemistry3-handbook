"""F7, Chapter 5, fig:mtx-diagonal. The half turn of water: only the square of the oxygen atom lies on the diagonal."""

import numpy as np
from _f7 import RIGHT, TURN, page
from _f7_05 import SHADE, WATER, frame, mark, square, tiles, water

from chb.figlib import FULL, figure

GO = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])


@figure("f7-05-diagonal-only", size=(FULL, 2.5), kind="drawing",
        alt="Left, water with a blue upright axis. The oxygen atom on the axis has a green ring, and a double arrow joins the two hydrogen atoms. Middle, a square of 9 by 9 boxes with three frames along the diagonal. The first, for oxygen, is green and has filled boxes. The other two are broken and empty, because the filled squares of the hydrogen atoms, in grey, lie beside the diagonal. Right, the sum minus 1, minus 1, plus 1 is minus 1.")
def diagonal(c):
    page(c, FULL, 2.5)
    c.segment((2.0, 1.2), (2.0, 4.75), color=TURN, width=1.3)
    mark(c, (2.0, 4.95), 2)
    o, h1, h2 = water(c, (2.0, 3.0), 1.35, 0.27)
    c.circle(o, 0.27 * 1.25 + 0.1, color=RIGHT, width=1.9)
    c.path([(2.0 + 0.85 * t, h1[1] - 0.8 + 0.42 * t * t) for t in np.linspace(-1, 1, 25)], color="muted", width=1.2, arrow="<->")
    names, cell = (r"\mathrm{O}", r"\mathrm{H}_1", r"\mathrm{H}_2"), 0.54
    m = np.kron(GO, WATER["C2"])
    corner = tiles(c, (7.0, 2.85), m, cell, blocks=3, heads=names, side=names, only=lambda i, j: i < 3 and j < 3)
    for i in range(9):
        for j in range(9):
            if m[i, j] and i >= 3:
                x, y = corner[0] + j * cell, corner[1] - i * cell
                square(c, (x, y - cell), (x + cell, y), color="muted", fill=SHADE, width=0.5)
    for k in range(3):
        frame(c, corner, cell, 3 * k, 3 * k, 3, color="muted" if k else RIGHT, width=1.2 if k else 2.2, pad=-0.04 if k else 0.03, dash="dashed" if k else "solid")
    assert np.trace(m) == np.trace(WATER["C2"]) == -1
    c.label((11.75, 3.3), "-1-1+1", pos="center", color=RIGHT)
    c.label((11.75, 2.6), "=-1", pos="center", color=RIGHT)
