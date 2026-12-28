"""T6, Chapter 3, fig:sel-check-loop. The share of A along the tube for a loop of 0, 3 and 30."""

import math

from _t6 import TUBE, curve, page, plot, says, words
from _t6_03 import loopdoor

from chb.figlib import FULL, figure


@figure("t6-03-check-loop", size=(FULL, 2.9), kind="graph",
        alt="Three curves of the share of A along a tube. One falls from 1.00 to 0.14, one from 0.46 to 0.28, and one is nearly "
            "flat, from 0.35 to 0.33. They carry the names P, Q and R and no loop.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.5, 1.4, 10.4, 6.2), (0, 1), (0, 1), (0, 0.5, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), "part of the tube", "share of A")
    for r, ink, name, lift in ((3, "#0F6868", "P", 0.3), (0, TUBE, "Q", 0.3), (30, "#7C3AED", "R", -0.3)):
        d = loopdoor(r, 2)
        curve(c, at, lambda u: d * math.exp(-2 * u / (1 + r)), 0, 1, colour=ink, width=2.2, dash={3: "dashed", 0: "solid", 30: "dotted"}[r])
        u = 0.12 if r == 0 else 0.25
        x, y = at(u, d * math.exp(-2 * u / (1 + r)))
        words(c, x + (0.25 if r == 0 else 0), y + lift, name, colour=ink)
    words(c, 10.8, 4.6, ["Which curve", "has the loop", "of 0, 3, 30?"], pos="right")
    says(c, 13.2, 0.3, "computed, first order, two chances")
