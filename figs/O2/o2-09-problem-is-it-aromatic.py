"""O2, Chapter 9, fig:bnz-problem-ten. Two shapes for a ring of ten carbon atoms with five double bonds."""

import numpy as np
from _o2_09 import THREE, WRONG, fused, out, page, sticks, words

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-09-problem-is-it-aromatic", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rings of ten carbon atoms with five double bonds. On the left a regular ring with ten equal corners and all hydrogen atoms outside. On the right a long ring in the shape of two "
            "rings of six without the bond in the middle: eight hydrogen atoms point outwards, and two point inwards to each other.")
def two(c):
    page(c, FULL, H)
    y = 2.98
    p = sticks(c, 3.3, y, 10, (0, 2, 4, 6, 8), bondlength=1.05, width=1.4, start=108)
    for q in p:
        out(c, q, (3.3, y), "H", 0.4, "muted")
    x, b = 9.8, 1.3
    q = fused(c, x, y, THREE[1], b, 1.4, middle=False)
    for name in ("1", "2", "3", "4", "5", "6", "7", "8"):
        side = x + (1 if name in "1234" else -1) * b * 0.866
        out(c, q[name], (side, y), "H", 0.4, "muted")
    for name in ("4a", "8a"):
        s = np.sign(y - q[name][1])
        c.path([q[name], q[name] + np.array([0, 0.27 * s])], color=WRONG, width=1.4)
        words(c, q[name][0], q[name][1] + 0.45 * s, r"$\mathrm{H}$", WRONG)
