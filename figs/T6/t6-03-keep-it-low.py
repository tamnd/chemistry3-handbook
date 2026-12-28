"""T6, Chapter 3, fig:sel-keep-it-low. The same box with 24 and with 6 molecules of A. Lines join the pairs that are closer than a fixed distance."""

import math

from _t6 import GREY, WRONG, mol, page, rect, says, scatter, words

from chb.figlib import FULL, figure

NEAR = 0.88
def pairs(p):
    return [(u, v) for i, u in enumerate(p) for v in p[i + 1:] if math.dist(u, v) < NEAR]


full = [scatter(24, 0.4, 1.5, 6.2, 6.4, r=0.16, seed=s) for s in range(1, 400)]
thin = [scatter(6, 7.2, 1.5, 13.0, 6.4, r=0.16, seed=s) for s in range(1, 400)]
MEAN = [sum(len(pairs(p)) for p in z) / len(z) for z in (full, thin)]
assert 13 < MEAN[0] / MEAN[1] < 25


@figure("t6-03-keep-it-low", size=(FULL, 3.0), kind="particles",
        alt="Two boxes of the same size. In the left one are 24 violet molecules and many short lines that join close pairs. In the "
            "right one are 6 molecules and only one pair or none. Below stands how many pairs were counted.")
def views(c):
    page(c, FULL, 3.0)
    for x0, p, n in ((0.4, full[10], 24), (7.2, next(z for z in thin if len(pairs(z)) == 1), 6)):
        rect(c, x0, 1.5, x0 + 5.8, 6.4, colour=GREY, width=1.2)
        for u, v in pairs(p):
            c.segment(u, v, color=WRONG, width=2.0)
        for q in p:
            mol(c, *q, "A", r=0.16)
        k = len(pairs(p))
        words(c, x0 + 2.9, 6.85, f"{n} molecules")
        words(c, x0 + 2.9, 1.05, f"{k} close pair" + ("" if k == 1 else "s"), colour=WRONG)
    says(c, 13.0, 0.35, "simulated places, a pair counts below a fixed distance")
