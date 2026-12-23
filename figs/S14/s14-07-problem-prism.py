"""S14, Chapter 7, fig:rng-problem-prism. The prism of Ladenburg with six numbered corners."""

import numpy as np
from _s14 import page

from chb.figlib import WIDE, figure

LOW = [np.array(p) for p in ((3.2, 0.75), (5.9, 0.35), (7.3, 1.55))]
UP = np.array([0.0, 2.6])


@figure("s14-07-problem-prism", size=(WIDE, 1.75), kind="structure",
        alt="A prism with two triangles, one above the other. The corners of the upper triangle have the numbers 1, 2, 3. The corners 4, 5, 6 of the lower "
            "triangle stand under 1, 2 and 3. Nine edges join the corners, and the hidden edge from 4 to 6 is dashed.")
def prism(c):
    page(c, WIDE, 1.75)
    top = [p + UP for p in LOW]
    for a, b, dash in ((0, 1, "solid"), (1, 2, "solid"), (0, 2, "dashed")):
        c.segment(LOW[a], LOW[b], dash=dash, width=1.3)
        c.segment(top[a], top[b], width=1.3)
    for a, b in zip(LOW, top, strict=True):
        c.segment(a, b, width=1.3)
    for k, (p, u) in enumerate(zip(top + LOW, ((-0.32, 0.1), (0.05, -0.34), (0.32, 0.1), (-0.32, 0), (0.36, -0.05), (0.32, 0)), strict=True), 1):
        c.circle(p, 0.09, n=24, fill="ink", color=None)
        c.text(p + (u if k != 2 else (0.3, -0.24)), str(k), gap=0)
