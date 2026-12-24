"""B1, Chapter 4, fig:pep-two-drawings. The two drawings of a flat link."""

import math

import numpy as np
from _b1 import MINUS, PLUS, STRUT, page
from _b1_03 import CUT, _go, bond, write
from chb.figlib import FULL, figure


def pair(c, p, angle, r=0.25):
    """A lone pair: two dots beside the letter at p, in the direction of angle."""
    q, n = np.array(_go(p, angle, r)), np.array([-math.sin(math.radians(angle)), math.cos(math.radians(angle))])
    for s in (-0.075, 0.075):
        c.circle(q + s * n, 0.042, n=16, fill="ink", color=None)


@figure("b1-04-two-drawings-one-bond", size=(FULL, 2.2), kind="structure",
        alt="Two drawings of the same six atoms with an arrow with two heads between them. Left: C=O with two lone pairs on the oxygen, a single bond from C to N, "
            "and a lone pair on N. Right: a single bond from C to an oxygen with three lone pairs and a minus sign, and a double bond between C and N, "
            "with a plus sign on N. In both an alpha carbon stands on each side, and N has an H.")
def draw(c):
    page(c, FULL, 2.2)
    b = 1.2
    for x, second in ((1.3, False), (8.4, True)):
        a = (x, 2.15)
        k = _go(a, 30, b)
        n = _go(k, -30, b)
        z = _go(n, 30, b)
        o, h = _go(k, 90, 1.1), _go(n, 270, 0.95)
        bond(c, a, k, 1, (0, CUT))
        bond(c, k, n, 2 if second else 1, (CUT, CUT), width=1.0)
        bond(c, n, z, 1, (CUT, 0))
        bond(c, k, o, 1 if second else 2, (CUT, CUT))
        bond(c, n, h, 1, (CUT, CUT))
        for p, w in ((k, "C"), (n, "N"), (o, "O"), (h, "H")):
            write(c, p, w)
        for p, pos in ((a, "below"), (z, "above")):
            c.circle(p, 0.075, n=24, fill="ink", color=None)
            c.label(p, r"\mathrm{C}_\alpha", pos=pos, gap=4)
        for angle in ((180, 90, 0) if second else (150, 30)):
            pair(c, o, angle)
        if second:
            c.label((o[0] + 0.42, o[1] + 0.3), "-", pos="center", color=MINUS)
            c.label((n[0] + 0.32, n[1] + 0.32), "+", pos="center", color=PLUS)
        else:
            pair(c, n, 90)
    c.arrow((5.9, 2.7), (7.3, 2.7), both=True, width=1.4)
    c.text((2.9, 0.35), STRUT + "counts for more", color="mutedtext")
    c.text((10.0, 0.35), STRUT + "counts for less", color="mutedtext")
