"""B2, Chapter 13, phosphate turns it."""

import math

from _b2_13 import DOWN, ENZYME, GREY, PHOSPHATE, UP, bend, page, tint, words

from chb.figlib import FULL, figure

H = 2.5


@figure("b2-13-phosphate-turns-it", size=(FULL, H), kind="mechanism",
        alt="Left an enzyme with a bare OH group on a serine. Right the same enzyme with a phosphate there, and its working place has another shape. Above, an arrow to the right with a kinase, ATP goes in and ADP comes out. Below, an arrow to the left with a phosphatase, water goes in and a free phosphate comes out.")
def f(c):
    page(c, FULL, H)
    for x, on in ((2.3, False), (11.2, True)):
        pts = []
        for a in range(0, 361, 4):
            t, q = math.radians(a), 1.25
            if abs(a - (180 if not on else 0)) < 24 or abs(a - 360 - (180 if not on else 0)) < 24:
                q = 0.95 if not on else 0.6
            pts.append((x + 1.15 * q * math.cos(t), 3.1 + q * math.sin(t)))
        c.polygon(pts, fill=tint(ENZYME, 0.8), color=ENZYME, width=1.4)
        words(c, x - 0.25 if on else x + 0.15, 3.1, "enzyme")
        c.segment((x, 4.35), (x, 4.75), color="ink", width=1.4)
        words(c, x, 4.98, "O" if on else "OH")
        if on:
            c.segment((x, 5.2), (x, 5.42), color="ink", width=1.4)
            c.circle((x, 5.6), 0.2, fill=PHOSPHATE, color=PHOSPHATE, width=1.0)
            words(c, x + 0.35, 5.6, "phosphate", PHOSPHATE, pos="right")
        else:
            words(c, x + 0.4, 5.0, "of a serine", pos="right")
        words(c, x, 1.4, "with phosphate" if on else "without phosphate")
    c.arrow((4.4, 3.9), (9.1, 3.9), color=UP, width=2.2)
    c.arrow((9.1, 2.3), (4.4, 2.3), color=DOWN, width=2.2)
    words(c, 6.75, 3.55, "kinase", UP)
    words(c, 6.75, 2.65, "phosphatase", DOWN)
    bend(c, [(5.3, 5.0), (5.6, 4.0), (7.9, 4.0), (8.2, 5.0)], GREY, 1.2)
    words(c, 5.2, 5.25, "ATP", PHOSPHATE)
    words(c, 8.3, 5.25, "ADP", PHOSPHATE)
    bend(c, [(8.2, 1.2), (7.9, 2.2), (5.6, 2.2), (5.3, 1.2)], GREY, 1.2)
    words(c, 8.3, 0.95, "water")
    words(c, 5.2, 0.95, "free phosphate", PHOSPHATE)
