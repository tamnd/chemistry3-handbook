"""O1, Chapter 9, fig:eli-problem-rings. Four rings with a bromine atom and a tert-butyl group, for a problem."""

import math

import numpy as np
from _o1_09 import OUT, page, words

from chb.figlib import FULL, figure

BULK = r"\mathrm{C(CH_3)_3}"
# the corner of the large group (0 is at the top, clockwise; bromine is at the corner 2), and whether its bond comes to the front
FOUR = ((4, True), (4, False), (3, False), (3, True))
R = 0.72


def corner(o, k, r=R):
    t = math.radians(90 - 60 * k)
    return np.array([o[0] + r * math.cos(t), o[1] + r * math.sin(t)])


def bond(c, p, q, front, colour):
    """A bond to the front (a full wedge) or to the back (a broken one)."""
    d = (q - p) / np.linalg.norm(q - p)
    n = np.array([-d[1], d[0]])
    if front:
        c.polygon([p, q + 0.09 * n, q - 0.09 * n], fill=colour, color=None)
    else:
        for t in np.linspace(0.12, 1, 7):
            m = p + t * (q - p)
            c.segment(m - 0.09 * t * n, m + 0.09 * t * n, color=colour, width=0.9)


@figure("o1-09-problem-four-rings", size=(FULL, 1.55), kind="structure",
        alt="Four rings of six carbon atoms, A to D, each with Br on a bond to the front. The tert-butyl group is two places away with a bond to the front in A and to the back in B. It is on the next carbon "
            "atom with a bond to the back in C and to the front in D.")
def four_rings(c):
    page(c, FULL, 1.55)
    for k, (place, front) in enumerate(FOUR):
        o = ((1.9, 5.4, 8.6, 11.75)[k], 2.35)
        ring = [corner(o, j) for j in range(6)]
        for j in range(6):
            c.segment(ring[j], ring[(j + 1) % 6], color="ink", width=1.1)
        q = corner(o, 2, R + 0.46)
        bond(c, ring[2], q, True, OUT)
        c.label(q + [0.2, -0.13], r"\mathrm{Br}", pos="center", color=OUT)
        q = corner(o, place, R + 0.46)
        bond(c, ring[place], q, front, "ink")
        c.label(q + ([-0.24, -0.27] if place == 4 else [0, -0.24]), BULK, pos="center")
        words(c, o[0] - 1.4, 3.6, "ABCD"[k])
