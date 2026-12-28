"""B3, Chapter 10, fig:swi-fold-change-line. The share 1/(1 + w) with w = n/4.6e6 exp(energy) for 13, 15 and 17 RT, and the point with one half on each line."""

import math

from _b3 import page
from _b3_01 import words
from _b3_10 import BRAKE, WORKER, WRONG_PLACES, logplot, span, weight
from chb.figlib import FULL, figure


@figure("b3-10-fold-change-line", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three falling lines on two scales in steps of ten, for 13, 15 and 17 RT. A stronger grip moves the line to the left. Small circles mark the half at about 10, 1.4 and 0.19 copies.")
def fold_line(c):
    page(c, FULL, 3.1)
    at = logplot(c, 1.7, 1.2, 10.4, 5.9, (-1, 3), (-4, 0), "repressors in a cell", "with repressor / without")
    for e, ink in ((13, "#1D4ED8"), (15, BRAKE), (17, WORKER)):
        c.path([at(n, 1 / (1 + weight(n, e))) for n in span(0.1, 1000)], color=ink, width=1.9)
        c.circle(at(WRONG_PLACES * math.exp(-e), 0.5), 0.1, fill="white", color=ink, width=1.3)
        p = at(1000, 1 / (1 + weight(1000, e)))
        c.text((p[0] + 0.1, p[1]), rf"${e}\,RT$", pos="right", color=ink, gap=0)
