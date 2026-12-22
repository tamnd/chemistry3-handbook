"""F1, Chapter 8, fig:vec-bare-numbers. The pair 1/3, 2/3 on three floors, to one scale."""

import math

import numpy as np
from _f1_08 import EDGE_A, SECOND, TURNED, atom

from chb.figlib import FULL, figure, tint


@figure("f1-08-bare-numbers", size=(FULL, 1.9), panels=3, kind="drawing",
        alt="Three floors to one scale: a square with the edge 1 angstrom, a square with the edge 5.64, and the leaning floor of ice "
            "with the edge 4.506. In each the point one third and two thirds is marked. Its distance from the corner is 0.75, 4.20 and 2.60 angstrom.")
def bare_numbers(*panels):
    k = 0.55
    north = np.array([0.0, 1.0])
    for c, edge, up, far, words in zip(panels, (1.0, 5.640, EDGE_A), (north, north, TURNED), ("0.75", "4.20", "2.60"),
                                       ("ångströms", "shares in salt", "shares in ice"), strict=True):
        c.fixed = 1.0
        a, b = k * edge * np.array([1.0, 0]), k * edge * up
        c.polygon([(0, 0), tuple(a), tuple(a + b), tuple(b)], fill=tint("#6B7280", 0.88), color="muted", width=0.8)
        end = a / 3 + 2 * b / 3
        assert f"{math.hypot(*end) / k:.2f}" == far
        c.segment((0, 0), tuple(end), color=SECOND, width=1.5)
        c.point((0, 0), r=1.6)
        atom(c, end, "O", 0.12 if edge == 1 else 0.24)
        c.text(tuple(end) if edge == 1 else tuple(end / 2), far + " Å", pos="right", gap=14 if edge == 1 else 7, color=SECOND)
        c.view(*((-1.0, 2.6) if edge < 2 else (-0.3, 3.3) if edge > 5 else (-1.4, 2.7)), -0.25, 3.25)
        c.caption = words
