"""O2, Chapter 12, fig:amn-pair-into-ring. Five drawings of aniline."""

import numpy as np
from _o2_12 import PAIR, PROTON, charge, dots, page, resonance, sticks, words

from chb.figlib import FULL, figure

H = 1.75
S = 0.62


@figure("o2-12-pair-goes-into-the-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five drawings of aniline with double-headed arrows between them. In the first two the nitrogen atom has its pair and the ring has three double bonds in its two places. In the three others there "
            "is a double bond from the ring to a nitrogen atom with a plus sign, two double bonds in the ring, and a minus sign with a pair at the corner beside, at the corner opposite and at the other corner beside.")
def five(c):
    page(c, FULL, H)
    y = 1.65
    row = (((0, 2, 4), None), ((1, 3, 5), None), ((2, 4), 1), ((1, 4), 3), ((1, 3), 5))
    for k, (doubles, minus) in enumerate(row):
        x = 1.15 + 2.79 * k
        p = sticks(c, x, y, 6, doubles, bondlength=S)
        n = p[0] + (0, S + 0.05)
        if minus is None:
            c.path([p[0], n - (0, 0.2)], color="ink", width=1.1)
        else:
            for s in (-0.06, 0.06):
                c.path([p[0] + (s, 0), n + (s, -0.2)], color="ink", width=1.1)
            u = (p[minus] - (x, y)) / np.linalg.norm(p[minus] - (x, y))
            dots(c, p[minus], (x, y), 0.15)
            charge(c, n[0] - 0.33, n[1] + 0.2, "+", PROTON, 0.14)
            charge(c, *(p[minus] + 0.4 * u), "-", PAIR, 0.14)
        words(c, n[0] + 0.1, n[1], r"$\mathrm{NH_2}$", PAIR if minus is None else "ink")
        if minus is None:
            dots(c, n, n - (0, 1), 0.3)
        if k:
            resonance(c, x - 1.75, y, 0.72)
