"""P5, Chapter 6, fig:nmd-straight. A turn about its own line moves no atom, and the bend goes in two directions."""

import math

from _p5 import GREY, SHAKE, TURN, page
from _p5_06 import row

from chb.figlib import figure


@figure("p5-06-straight-molecule-has-one-more", size=(5.3, 2.0), kind="drawing",
        alt="Left, a straight molecule of carbon dioxide with a line through all three atoms and a round arrow about this line. The words say that no atom moves. Right, the same molecule two times: once with arrows up and down for the bend, and once with a dot and crosses for the bend to the reader and away.")
def straight(c):
    page(c, 5.3, 2.0)
    c.segment((6.0, 0.3), (6.0, 4.9), color="light", width=0.7)
    c.segment((0.4, 2.7), (5.7, 2.7), color=TURN, width=0.8, dash="dashed")
    row(c, 2.9, 2.7, size=1.45)
    ring = [(4.95 + 0.14 * math.cos(t), 2.7 + 0.5 * math.sin(t)) for t in [math.radians(60 + 5 * k) for k in range(58)]]
    c.path(ring, color=TURN, width=1.4)
    c.arrow(ring[-2], ring[-1], color=TURN, width=1.4)
    c.text((3.0, 0.5), r"\strut a turn that moves no atom", size="small")
    for y, words in ((3.7, "up and down"), (1.6, "to you and away")):
        spots = row(c, 8.6, y, size=1.2)
        for n, (px, py) in enumerate(spots):
            if y > 3:
                s = 1 if n == 1 else -1
                c.arrow((px, py + 0.32 * s), (px, py + (0.95 if n == 1 else 0.7) * s), color=SHAKE, width=1.5)
            else:
                c.circle((px, py + 0.5), 0.15, color=SHAKE, width=1.2)
                if n == 1:
                    c.circle((px, py + 0.5), 0.04, color=SHAKE, width=1.0, fill=SHAKE)
                else:
                    for s in (-1, 1):
                        c.segment((px - 0.1, py + 0.5 - 0.1 * s), (px + 0.1, py + 0.5 + 0.1 * s), color=SHAKE, width=1.2)
        c.text((10.35, y), r"\strut " + words, pos="right", size="small", gap=0)
    c.text((9.6, 0.5), r"\strut two dances, one place: 667 cm$^{-1}$", size="small")
    c.segment((10.35, 2.65), (13.0, 2.65), color=GREY, width=0.5)
