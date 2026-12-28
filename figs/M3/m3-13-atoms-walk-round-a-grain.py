"""M3, Chapter 13. A grain that is pulled, and the ways of its atoms from the sides to the ends."""

import math

from _m3 import CERAMIC, CRACK, FILL, LINE, MARK, METAL, PULL, arrow, page, says, soft, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-atoms-walk-round-a-grain", size=(FULL, 3.2), kind="particles",
        alt="A large grain with six corners between pale neighbours, pulled up and down by blue arrows. Orange arrows start at the "
            "left and right side of the grain and lead along its border to the upper and the lower end. Two thin dashed arrows go "
            "through the inside of the grain. A dotted outline shows the grain later: a little longer and a little narrower.")
def views(c):
    page(c, FULL, 3.2)
    X, Y = 5.2, 3.95
    g = [(X - 1.9, Y - 0.95), (X - 1.9, Y + 0.95), (X, Y + 1.95), (X + 1.9, Y + 0.95), (X + 1.9, Y - 0.95), (X, Y - 1.95)]
    later = [(X - 1.72, Y - 1.02), (X - 1.72, Y + 1.02), (X, Y + 2.3), (X + 1.72, Y + 1.02), (X + 1.72, Y - 1.02), (X, Y - 2.3)]
    c.path(g, closed=True, color=LINE, width=1.8, fill=tint(METAL, 0.72), layer=FILL)
    for p in g:
        u, v = p[0] - X, p[1] - Y
        d = math.hypot(u, v)
        c.segment(p, (p[0] + 0.75 * u / d, p[1] + 0.75 * v / d), color=LINE, width=1.4)
    c.path(later, closed=True, color=CRACK, width=1.3, dash="dotted", layer=MARK)
    for i in (-1, 1):
        for j in (-1, 1):
            way = soft([(X + i * 2.12, Y + 0.25 * j), (X + i * 2.12, Y + 1.05 * j), (X + i * 1.25, Y + 1.62 * j), (X + i * 0.55, Y + 2.0 * j)], closed=False)
            c.path(way, color=CERAMIC, width=2.2, arrow="->", layer=MARK)
            c.path(soft([(X + i * 1.55, Y + 0.18 * j), (X + i * 0.8, Y + 0.45 * j), (X + i * 0.35, Y + 1.2 * j)], closed=False), color=CERAMIC, width=1.1, dash="dashed", arrow="->", layer=MARK)
    for k in range(5):
        for i in (-1, 1):
            c.circle((X + i * 1.72, Y - 0.7 + 0.35 * k), 0.09, fill=CERAMIC, color=CERAMIC, width=0.6, layer=MARK)
    for j in (-1, 1):
        arrow(c, X, Y + 2.65 * j, X, Y + 3.45 * j, colour=PULL, width=2.4)
    words(c, 8.35, 5.9, [r"\textbf{along the border}", "a fast road: the atoms", "are packed loosely"], pos="right", colour=CERAMIC)
    words(c, 8.35, 3.95, [r"\textbf{through the grain}", "slower"], pos="right", colour=CERAMIC)
    words(c, 8.35, 2.35, [r"\textbf{dotted: later}", "longer and narrower,", "far too much here"], pos="right", colour=CRACK)
    words(c, X + 0.25, Y + 3.2, "pull", pos="right", colour=PULL)
    says(c, 13.2, 0.3, "drawn")
