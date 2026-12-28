"""T6, Chapter 3, fig:sel-slow-feed. A vessel with all of A in it and a thin feed of the partner D that is used up near the place where it falls in."""

import math

from _t6 import A, B, GREY, LINE, MARK, STEEL, mol, page, says, scatter, words
from _vessels import batch

from chb.figlib import FULL, figure


@figure("t6-03-slow-feed", size=(FULL, 2.9), kind="apparatus",
        alt="A stirred vessel, two thirds full, with many violet molecules of A. A thin pipe from above lets single dark triangles "
            "of D fall in. Near the place where they enter, some molecules of B with a ring are drawn. No pipe leads out.")
def views(c):
    page(c, FULL, 2.9)
    t = batch(c, 5.0, 0.8, w=4.2, h=4.4, level=0.72, left=0.6)
    box = (3.0, 0.95, 7.0, 3.85)
    drops = [(6.35, 5.75), (6.35, 5.2), (6.35, 4.6)]
    near = (6.35, 3.6)
    for i, p in enumerate(scatter(34, *box, r=0.13, seed=11)):
        if abs(p[0] - 5.0) < 0.22 or (abs(p[1] - 1.27) < 0.35 and abs(p[0] - 5.0) < 1.35):
            continue
        mol(c, *p, "B" if math.dist(p, near) < 1.0 else "A", r=0.13)
    def bit(x, y, r=0.13):
        c.polygon([(x - r, y - 0.8 * r), (x + r, y - 0.8 * r), (x, y + r)], fill=STEEL, color=LINE, width=0.8, layer=MARK)


    for p in drops:
        bit(*p)
    c.path([(9.0, 6.75), (6.23, 6.75), (6.23, 6.05)], color=LINE, width=1.4)
    c.path([(9.0, 6.51), (6.47, 6.51), (6.47, 6.05)], color=LINE, width=1.4)
    c.arrow((9.9, 6.63), (9.15, 6.63), width=1.3)
    words(c, 10.05, 6.63, "D, a little at a time", pos="right")
    c.segment((6.95, 3.5), (8.5, 4.3), color=GREY, width=0.8)
    words(c, 8.65, 4.4, ["D meets much A", "and is used up here"], pos="right", colour=B)
    words(c, 8.65, 2.2, ["all of A is in the vessel", "from the start"], pos="right", colour=A)
    c.segment((6.95, 2.2), (8.5, 2.2), color=GREY, width=0.8)
    words(c, 0.2, 3.0, ["nothing", "flows out"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "not to scale")
