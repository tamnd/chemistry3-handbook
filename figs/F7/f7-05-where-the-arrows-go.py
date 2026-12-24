"""F7, Chapter 5, fig:mtx-where-arrows. The arrows x and y before and after a turn, and the columns."""

import numpy as np
from _f7 import TURN, around, page
from _f7_05 import DARK, TWO, X, Y, arrows2, matrix, polar

from chb.figlib import FULL, figure


@figure("f7-05-where-the-arrows-go", size=(FULL, 2.4), kind="drawing",
        alt="Left, an arrow x to the right and an arrow y upward, each one step long. In the middle the same arrows after a turn by 120 degrees: x points to the upper left and y to the lower left. Broken lines show how far left and how far up the tip of x is. Right, a square of four numbers: the first column has the numbers of the tip of x, minus one half and 0.87, and the second those of y, minus 0.87 and minus one half.")
def columns(c):
    page(c, FULL, 2.4)
    r = 1.75
    for at in ((2.3, 2.75), (7.0, 2.95)):
        c.circle(at, r, color="light", width=0.8)
        c.circle(at, 0.05, color=None, fill=DARK)
    arrows2(c, (2.3, 2.75), r, np.eye(2))
    c.text((2.3, 0.4), "before", tick=True)
    at, m = (7.0, 2.95), TWO["C3"]
    arrows2(c, at, r, np.eye(2), faint=True, names=("", ""))
    around(c, at, 0.55, 4, 112, TURN)
    c.label(polar(0.85, 60, at), r"120^\circ", pos="center", size="small", color=TURN)
    tip = polar(r, 120, at)
    c.segment(tip, (tip[0], at[1]), color=X, width=0.8, dash="dashed")
    c.segment(tip, (at[0], tip[1]), color=X, width=0.8, dash="dashed")
    arrows2(c, at, r, m)
    c.text((7.0, 0.4), "after", tick=True)
    matrix(c, (11.55, 2.85), m, cell=(1.05, 0.95), heads=("x", "y"), columns=(X, Y))
