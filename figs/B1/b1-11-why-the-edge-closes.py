"""B1, Chapter 11, fig:lip-edge. A flat piece of a sheet, a cup and a closed ball, all with the same area, cut open."""

import math

import numpy as np
from _b1 import page
from _b1_11 import EDGE, GREY, SEA, arrow, heading, lipid, polar, say
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.55
DISC, CUP, HALF, HEAD_R = 2.15, 1.7, 0.36, 0.105           # the radius of the disc, that of the cup, half of the sheet, and a head


def bent(c, o, rho, a0, a1, closed=False):
    """Two layers along an arc with the radius rho from a0 to a1."""
    for s in (1, -1):
        r = rho + s * HALF
        n = round(math.radians(a1 - a0) * r / 0.25)
        for k in range(n + (0 if closed else 1)):
            a = a0 + (a1 - a0) * k / n
            lipid(c, o + polar(a, r), a + (180 if s > 0 else 0), 2, HALF - 0.03, HEAD_R, seed=31 * k + s + 5, soft=0.02, width=0.8)


@figure("b1-11-why-the-edge-closes", size=(FULL, H), kind="drawing",
        alt="Three steps with arrows. A flat piece of a sheet from the side, with a red mark at both ends. The same piece bent to a cup, with the red ends nearer to each other. A closed ball without an end and with water inside.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.1, 0.95), (13.36, 0.95), (13.36, 5.6), (0.1, 5.6)], color=None, fill=SEA, layer=FILL)
    for x, name in ((2.65, "flat"), (7.45, "a cup"), (11.7, "closed")):
        heading(c, x, 6.05, name)
    y = 3.3
    for s in (1, -1):
        for k in range(18):
            x = 2.65 - DISC + 2 * DISC * k / 17
            lipid(c, (x, y + s * HALF), -90 * s, 2, HALF - 0.03, HEAD_R, seed=9 * k + s + 3, soft=0.02, width=0.8)
    for s in (1, -1):
        c.segment((2.65 + s * (DISC + 0.2), y - 0.32), (2.65 + s * (DISC + 0.2), y + 0.32), color=EDGE, width=3)
    half = math.degrees(math.acos(1 - DISC ** 2 / (2 * CUP ** 2)))    # a cap of a ball with the area of the disc
    o = np.array((7.45, 4.05))
    bent(c, o, CUP, 270 - half, 270 + half)
    d = math.degrees(0.2 / CUP)
    for a in (270 - half - d, 270 + half + d):
        c.segment(o + polar(a, CUP - 0.32), o + polar(a, CUP + 0.32), color=EDGE, width=3)
    bent(c, np.array((11.7, 3.3)), DISC / 2, 0, 360, True)
    say(c, 11.7, 3.3, "water", GREY)
    arrow(c, (5.1, 5.2), (5.75, 5.2))
    arrow(c, (9.4, 5.2), (10.05, 5.2))
    say(c, 2.65, 0.5, "long edge", EDGE)
    say(c, 7.45, 0.5, "shorter edge", EDGE)
    say(c, 11.7, 0.5, "no edge", GREY)
