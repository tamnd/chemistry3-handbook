"""B3, Chapter 13, fig:sqc-unread. The unread share exp(-c), with the points from real reads of the phage lambda (data/B3/pore-reads)."""

import math

from _b3_01 import plot, words
from _b3_12 import SHORT_ONE, TO_RIGHT, page
from chb.figlib import FULL, figure

REAL = {0.5: 0.5558, 1: 0.3202, 2: 0.1181, 3: 0.0461, 5: 0.0094}


@figure("b3-13-unread-letters", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A blue curve of the unread share in percent against the coverage from 0 to 6. It falls from 100 to 37 at coverage 1, to 14 at 2 and to under 1 at 5. Five orange points of real reads lie near it: a little below at 0.5, 1, 2 and 3, and nearly on it at 5.")
def unread(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.6, 1.15, 8.6, 4.8, (0, 6), (0, 100), [0, 1, 2, 3, 4, 5, 6], [0, 25, 50, 75, 100], "coverage", "unread letters, percent")
    c.path([at(k / 20, 100 * math.exp(-k / 20)) for k in range(121)], color=SHORT_ONE, width=2.0)
    for u in (1, 2):
        p = at(u, 100 * math.exp(-u))
        words(c, p[0] + 0.15, p[1] + 0.3, f"{100 * math.exp(-u):.0f}", "right", SHORT_ONE)
    for u, share in REAL.items():
        c.circle(at(u, 100 * share), 0.13, fill=TO_RIGHT, color="white", width=0.8)
    c.segment((10.5, 4.9), (10.95, 4.9), color=SHORT_ONE, width=2.0)
    c.text((11.1, 4.9), r"$\mathrm{e}^{-c}$", pos="right", gap=0)
    c.circle((10.72, 4.3), 0.13, fill=TO_RIGHT, color="white", width=0.8)
    words(c, 11.1, 4.3, "real reads", "right")
