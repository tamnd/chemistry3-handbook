"""F1, Chapter 9, fig:eig-unit-square. The unit square and its image: every square of the paper gets the same new shape."""

import numpy as np

from _f1_09 import FIRST, SECOND, M

from chb.figlib import FULL, figure
from chb.figlib import linalg


@figure("f1-09-unit-square", size=(FULL, 2.5), panels=2, kind="drawing",
        alt="Left: squared paper with a shaded unit square and the two unit arrows. Right: the same paper after the matrix. All squares "
            "are now equal narrow four-sided shapes. The first unit arrow ends at 0.80, 0.20 and the second one at 0.11, 0.89.")
def unit_square(left, right):
    k = 1.75
    for c, m in ((left, np.eye(2)), (right, M)):
        c.fixed = 1.0
        a, b = k * m[:, 0], k * m[:, 1]
        linalg.lattice(c, a, b, 0, 2, 0, 2, color="muted", width=0.5)
        c.region([(0, 0), a, a + b, b], color=KEEP_FILL, k=0.8)
        c.arrow((0, 0), a, color=FIRST, width=2.2)
        c.arrow((0, 0), b, color=SECOND, width=2.2)
    left.text((k, 0), "(1, 0)", pos="below", gap=5, color=FIRST)
    left.text((0, k), "(0, 1)", pos="left", gap=4, color=SECOND)
    right.text(k * M[:, 0], "(0.80, 0.20)", pos="below right", gap=3, color=FIRST)
    right.text(k * M[:, 1], "(0.11, 0.89)", pos="left", gap=6, color=SECOND)
    left.view(-1.0, 4.2, -0.5, 3.95)
    right.view(-1.5, 4.0, -0.5, 3.95)
    left.caption = "before"
    right.caption = "after the matrix"


KEEP_FILL = "#0F6868"
