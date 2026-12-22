"""F1, Chapter 9, fig:eig-prob-squares. The images of the unit square under three matrices that the reader has to find."""

from _f1_09 import FIRST, SECOND
from _f1_09e import SQUARES

from chb.figlib import FULL, figure


@figure("f1-09-prob-squares", size=(FULL, 2.2), panels=3, kind="drawing",
        alt="Three grids with a dashed unit square. In the first the blue side ends at (2, 1) and the red-brown one at (0, 1). In the second "
            "the blue side ends at (1, 0) and the red-brown one at (1, 1). In the third the blue side ends at (0, 1) and the red-brown "
            "one at (1, 0).")
def prob_squares(*cs):
    for c, m in zip(cs, SQUARES, strict=True):
        c.fixed = 1.1
        a, b = (m[0][0], m[1][0]), (m[0][1], m[1][1])
        s = (a[0] + b[0], a[1] + b[1])
        for i in range(4):
            c.path([(i, -0.4), (i, 2.4)], color="light", width=0.6)
        for i in range(3):
            c.path([(-0.4, i), (3.2, i)], color="light", width=0.6)
        c.region([(0, 0), a, s, b], color="muted", k=0.8)
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="muted", width=1.0, dash="dashed")
        c.path([a, s, b], color="muted", width=0.8)
        c.arrow((0, 0), a, color=FIRST, width=2.0)
        c.arrow((0, 0), b, color=SECOND, width=2.0)
        c.text((-0.1, -0.22), "0", pos="left", gap=0, color="muted")
        c.text((1, -0.22), "1", pos="center", gap=0, color="muted")
        c.text((2, -0.22), "2", pos="center", gap=0, color="muted")
        c.view(-0.45, 3.25, -0.5, 2.45)
