"""T2, Chapter 11, fig:scd-spin-instead-of-press. A spinning basket from above: the wall with its holes, the ring of crystals, and drops that
leave in straight lines."""

import math
import random

from _t2 import SUGAR, WATER, page, words
from _t2_11 import crystal
from chb.figlib import figure


@figure("t2-11-spin-instead-of-press", size=((4.77), 2.9), kind="drawing",
        alt="A ring with holes, seen from above, with crystals along its inner side. A round arrow shows the turning. Drops leave "
            "through the holes in straight lines.")
def views(c):
    page(c, (4.77), 2.9)
    m, r = (4.3, 3.55), 2.35
    for k in range(12):
        c.arc(m, r, 30 * k + 4, 30 * k + 26, color="ink", width=2.6)
    rng = random.Random(3)
    for q, n in ((2.12, 40), (1.82, 34)):
        for k in range(n):
            a = 2 * math.pi * k / n + rng.uniform(-0.03, 0.03)
            crystal(c, m[0] + q * math.cos(a), m[1] + q * math.sin(a), 0.3, rng.uniform(0, 6))
    c.arc(m, 1.15, 40, 330, color="ink", width=1.5, arrow="->")
    words(c, *m, "it turns")
    for k in range(12):
        a = math.radians(30 * k)
        p = (m[0] + (r + 0.06) * math.cos(a), m[1] + (r + 0.06) * math.sin(a))
        u = (-math.sin(a) + 0.12 * math.cos(a), math.cos(a) + 0.12 * math.sin(a))
        c.arrow(p, (p[0] + 0.85 * u[0], p[1] + 0.85 * u[1]), color=WATER, width=1.2)
    words(c, 8.1, 5.6, ["the wall forces", "the crystals round"], pos="right", colour=SUGAR)
    words(c, 8.1, 3.55, ["a drop finds a hole", "and flies straight on"], pos="right", colour=WATER)
    words(c, 8.1, 1.5, ["390 times its weight", "in a washing machine"], pos="right", colour="mutedtext")
