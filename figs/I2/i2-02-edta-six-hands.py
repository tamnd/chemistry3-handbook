"""I2, Chapter 2, fig:lig-edta. The EDTA ion with four charges, its lone pairs and its six hands."""

import math

from _i2_02 import discs, molecule, number, page, put

from chb.figlib import FULL, figure

HANDS = (5, 8, 1, 16, 12, 20)


@figure("i2-02-edta-six-hands", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="The EDTA ion drawn flat: two nitrogen atoms joined by a bridge of two carbon atoms, and two arms on each nitrogen that end in an acid "
            "group. Both nitrogen atoms and one oxygen atom of each acid group stand on coloured discs with the numbers 1 to 6. The other four oxygen "
            "atoms have lone pairs but no disc.")
def edta_six_hands(c):
    page(c, FULL, 2.75)
    d = put(c, molecule("edta-4"), (6.73, 3.5), bond=1.02, pairs="all")
    discs(c, d, HANDS, 0.23)
    mid = (6.73, 3.5)
    for k, n in enumerate(HANDS, 1):
        p = d.atom(n)
        if n in (5, 8):
            q = (p[0] + (0.42 if n == 5 else -0.42), p[1] + (0.42 if n == 5 else -0.42))
        else:
            s = math.dist(p, mid)
            q = (p[0] + 0.62 * (p[0] - mid[0]) / s, p[1] + 0.62 * (p[1] - mid[1]) / s)
            if abs(p[0] - mid[0]) < 1.5:
                q = (p[0] + (0.75 if p[0] > mid[0] else -0.75), p[1])
        number(c, q, k)
