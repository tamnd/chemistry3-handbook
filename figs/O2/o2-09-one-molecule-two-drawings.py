"""O2, Chapter 9, fig:bnz-two-drawings. The two drawings of benzene with the measured length at each bond."""

import numpy as np
from _o2_09 import BRICK, page, resonance, sticks, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-09-one-molecule-two-drawings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two drawings of the ring with a double-headed arrow between them. In the left one the double bonds are at three sides, in the right one at the other three. The number 139.7 "
            "stands at each of the twelve sides.")
def two(c):
    page(c, FULL, H)
    y = 3.55
    for x, d in ((3.2, (0, 2, 4)), (10.25, (1, 3, 5))):
        p = sticks(c, x, y, 6, d, bondlength=1.75, width=1.5)
        for k in range(6):
            m = (p[k] + p[(k + 1) % 6]) / 2
            u = (m - np.array([x, y])) / np.linalg.norm(m - np.array([x, y]))
            words(c, *(m + (0.33 + 0.27 * abs(u[0])) * u), "$139.7$", BRICK)
    resonance(c, 5.97, y, 1.5, width=1.6)
    words(c, 6.72, 0.45, "all lengths in pm, measured in the gas", "muted")
