"""F7, Chapter 5, fig:mtx-turn-axes. One mirror and three pairs of axes, with the four numbers for each pair."""

import numpy as np
from _f7 import MIRROR, page
from _f7_05 import DARK, X, Y, line, matrix, polar

from chb.figlib import FULL, figure

FIXED = 65


@figure("f7-05-turn-your-own-axes", size=(FULL, 2.75), kind="drawing",
        alt="The same slanting orange mirror line three times. The axes x and y are turned by 0, 20 and 50 degrees. The matrices are different: minus 0.64, 0.77, 0.77, 0.64, then 0, 1, 1, 0, then 0.87, one half, one half, minus 0.87. Under each of them the sum of the diagonal is 0.")
def axes(c):
    page(c, FULL, 2.75)
    for k, by in enumerate((0, 20, 50)):
        at = (2.2 + 4.5 * k, 4.85)
        c.segment(polar(1.75, FIXED + 180, at), polar(1.75, FIXED, at), color=MIRROR, width=1.7, dash="dashed")
        for color, word, a in ((X, "x", by), (Y, "y", by + 90)):
            c.arrow(at, polar(1.45, a, at), color=color, width=1.7)
            c.label(polar(1.72, a, at), word, pos="center", size="small", color=color)
        c.circle(at, 0.05, color=None, fill=DARK)
        m = line(FIXED - by)[:2, :2]
        q = np.array([[np.cos(np.radians(by)), -np.sin(np.radians(by))], [np.sin(np.radians(by)), np.cos(np.radians(by))]])
        assert np.allclose(q.T @ line(FIXED)[:2, :2] @ q, m, atol=1e-6) and abs(np.trace(m)) < 1e-6
        matrix(c, (at[0], 1.95), m, cell=(0.98, 0.72), heads=("x", "y"), columns=(X, Y))
        c.text((at[0], 0.55), "sum 0", size="small", tick=True)
