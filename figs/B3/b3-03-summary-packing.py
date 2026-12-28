"""B3, Chapter 3, fig:pkg-summary. The coil, the bead, the loop and the mark."""

import math

import numpy as np
from _b3 import DNA, page
from _b3_01 import lines, panel, words
from _b3_03 import bead, loop, pair_marks, ring_of, tangle
from chb.figlib import FULL, figure

WORDS = (("the coil", "keeps a number"), ("the bead", "takes half the charge"), ("the loop", "makes neighbours"), ("the mark", "is a few atoms"))


@figure("b3-03-summary-packing", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four pictures. A ring of DNA that crosses itself three times. A bead with two turns of thread. A loop with a ring at its foot. A pair of letters CG with a red dot on each C.")
def summary(c):
    page(c, FULL, 1.75)
    for k, rows in enumerate(WORDS):
        x0 = 0.1 + 3.33 * k
        x, y = x0 + 1.62, 2.75
        panel(c, x0, 0.1, x0 + 3.24, 4.3)
        lines(c, x, 0.95, rows)
        if k == 0:
            tangle(c, [(ring_of(3, 6.6, 0.24), DNA)], lambda p, x=x: (x + p[0], y + p[1]), width=2.2, gap=0.13)
        if k == 1:
            c.segment((x0 + 0.2, y + 0.33), (x - 0.9, y + 0.27), color=DNA, width=4)
            c.segment((x + 0.9, y - 0.4), (x0 + 3.04, y - 0.45), color=DNA, width=4)
            bead(c, x, y, 0.86, width=4)
        if k == 2:
            v = y - 0.95
            c.path([(x0 + 0.3, v - 0.02), (x - 0.5, v), (x - 0.18, v + 0.08), *loop(x, v + 0.02, 0.88, foot=9)[::-1], (x + 0.18, v + 0.08), (x + 0.5, v), (x0 + 2.94, v - 0.02)], color=DNA, width=2.0)
            c.path([(x + 0.34 * math.cos(t), v + 0.12 + 0.11 * math.sin(t)) for t in np.linspace(0, 6.3, 30)], color="#C2410C", width=2.4)
        if k == 3:
            pair_marks(c, x, y, "CG", (0,), (1,), "tb", 0.72, 0.72)
