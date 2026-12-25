"""M1, Chapter 11, fig:tac-helices-pack. Helices from above, in a scheme: each right-handed one has left-handed neighbours. The places are not to scale."""

import math

from _m1_11 import CRYSTAL, GREY, THREE, UP, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("m1-11-helices-pack", size=(FULL, 2.9), aspect="auto", kind="crystal",
        alt="Fifteen triangles in three rows, each seen along the axis of a helix. Full triangles with an arrow one way and open triangles with an arrow the other way stand in turn, like the fields of a chess board.")
def helices_pack(c):
    page(c, FULL, 2.9)
    for i in range(5):
        for j in range(3):
            x, y, right = 1.4 + 1.75 * i, 6.1 - 1.9 * j, (i + j) % 2 == 0
            colour, s = (CRYSTAL, 1) if right else (THREE, -1)
            pts = [(x + 0.42 * math.cos(math.radians(90 * s + 120 * k)), y + 0.42 * math.sin(math.radians(90 * s + 120 * k))) for k in range(3)]
            c.polygon(pts, fill=tint(colour, 0.35 if right else 0.93), color=colour, width=1.4)
            for p in pts:
                c.circle(p, 0.13, fill=UP, color="white", width=0.6)
            a = [(x + 0.72 * math.cos(math.radians(t)), y + 0.72 * math.sin(math.radians(t))) for t in (range(200, 341, 10) if right else range(160, 19, -10))]
            c.path(a, color=colour, width=1.0)
            c.arrow(a[-2], a[-1], color=colour, width=1.0)
    for y, colour, k, rows_ in ((5.2, CRYSTAL, 0.35, ("winds like", "a right-handed screw")), (3.1, THREE, 0.93, ("winds like", "a left-handed screw"))):
        c.polygon([(9.85, y + 0.0), (10.25, y + 0.0), (10.05, y + 0.35)], fill=tint(colour, k), color=colour, width=1.4)
        lines(c, 10.5, y + 0.35, rows_, pos="right")
    words(c, 0.4, 0.4, "each stick is one chain, seen from its end", pos="right", colour=GREY)
