"""T2, Chapter 8, fig:eqs-two-liquids-a-stage. A funnel with two liquids before, during and after the shaking."""

from _t2 import GREY, MOLECULES, WATER
from _t2_08 import MARK, SUGAR, funnel, math, page, tint, words

from chb.figlib import FULL, figure

import random


@figure("t2-08-two-liquids-a-stage", size=(FULL, 2.95), kind="apparatus",
        alt="Three funnels. Before: all dots are in the lower, watery layer. During: small drops of the oily liquid float in the "
            "watery one, and dots are in both. After: two layers again, with three of four dots in the upper one.")
def views(c):
    page(c, FULL, 2.95)
    rng = random.Random(4)


    def spots(x, low, high, n, half):
        out = []
        while len(out) < n:
            p = (x + rng.uniform(-half, half), rng.uniform(low, high))
            if all(math.dist(p, q) > 0.26 for q in out):
                out.append(p)
        return out


    oil, wet = tint(MOLECULES, 0.7), tint(WATER, 0.65)
    for x, name in ((2.2, "before"), (6.7, "you shake"), (11.2, "after")):
        words(c, x, 6.95, name)
        funnel(c, x, 0.75, 2.7, 5.6, oil, wet, drops=name == "you shake")
    for p in spots(2.2, 2.15, 3.35, 16, 0.65):
        c.circle(p, 0.075, fill=SUGAR, color=SUGAR, width=0.3, layer=MARK)
    drops = []
    while len(drops) < 17:
        q = (6.7 + rng.uniform(-0.8, 0.8), rng.uniform(2.75, 5.1))
        if all(math.dist(q, w) > 0.45 for w in drops):
            drops.append(q)
    for i, q in enumerate(drops):
        c.circle(q, 0.2, fill=oil, color=GREY, width=0.7)
        if i < 10:
            c.circle(q, 0.075, fill=SUGAR, color=SUGAR, width=0.3, layer=MARK)
    for q in ((6.45, 2.0), (6.95, 2.15), (6.7, 2.45), (6.55, 1.75), (6.85, 1.8), (6.2, 2.35)):
        c.circle(q, 0.075, fill=SUGAR, color=SUGAR, width=0.3, layer=MARK)
    for p in [*spots(11.2, 4.1, 5.15, 12, 0.85), *spots(11.2, 2.3, 3.5, 4, 0.55)]:
        c.circle(p, 0.075, fill=SUGAR, color=SUGAR, width=0.3, layer=MARK)
    c.arrow((4.0, 3.5), (4.9, 3.5), color="ink", width=1.4)
    c.arrow((8.5, 3.5), (9.4, 3.5), color="ink", width=1.4)
    words(c, 4.45, 5.4, "oily", colour=MOLECULES)
    words(c, 4.45, 2.3, "watery", colour=WATER)
