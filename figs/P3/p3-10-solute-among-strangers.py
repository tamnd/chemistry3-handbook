"""P3, Chapter 10, fig:mix-solute-among-strangers. One, two and many molecules of a rare substance in a solvent."""

import math

from _p3 import page
from _p3_10 import FIRST, SECOND, ball

from chb.figlib import FULL, figure

H = 2.25
NX, NY, R0 = 8, 7, 0.235
RARE = ({(3, 3)}, {(1, 5), (5, 2)}, {(1, 1), (2, 1), (1, 4), (2, 4), (2, 5), (4, 3), (5, 3), (4, 5), (6, 1), (6, 5), (5, 0), (3, 2)})


def place(x0, i, j):
    return x0 + 0.3 + 0.47 * i + (0.235 if j % 2 else 0), 1.5 + 0.41 * j


@figure("p3-10-solute-among-strangers", size=(FULL, H), kind="particles",
        alt="Three boxes with the same number of molecules. In the first one brown molecule is ringed by blue ones. In the second two brown molecules "
            "stand far apart, each ringed by blue ones. In the third there are twelve brown ones and many of them touch each other.")
def strangers(c):
    page(c, FULL, H)
    words = (("one stranger", "pressure $p$"), ("two of them", "pressure $2p$"), ("a crowd: they meet", "the line has ended"))
    for k, rare in enumerate(RARE):
        x0 = 0.35 + 4.4 * k
        c.rounded_rect(x0, 1.15, x0 + 4.1, 4.35, 0.08, color="ink", width=0.7)
        for i in range(NX):
            for j in range(NY):
                p = place(x0 + 0.02, i, j)
                ball(c, p, FIRST if (i, j) in rare else SECOND, R0 - 0.02)
        if k < 2:
            for q in rare:
                c.circle(place(x0 + 0.02, *q), 0.72, color="ink", width=1.2)
        else:
            pts = [place(x0 + 0.02, *q) for q in sorted(rare)]
            for a in range(len(pts)):
                for b in range(a):
                    if math.dist(pts[a], pts[b]) < 0.5:
                        c.segment(pts[a], pts[b], color="ink", width=1.8)
        c.text((x0 + 2.05, 5.0), words[k][0])
        c.text((x0 + 2.05, 0.6), words[k][1])
