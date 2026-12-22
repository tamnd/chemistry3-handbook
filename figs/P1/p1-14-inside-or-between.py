"""P1, Chapter 14, fig:sti-inside-or-between. The bond inside a molecule and the pull between two of them, to one scale."""

import math

from _p1_14 import PULL, pull

from chb.figlib import FULL, elements, figure

COLOURS = "real"   # red oxygen, white hydrogen
BOND, GAP, HALF = 95.8, 280.0, math.radians(104.5 / 2)       # pm, pm from O to O in the drawing, half the angle of water
U = 0.026                                                    # units for 1 pm


def water(c, p, axis):
    """Sticks to the two H. axis is the direction in the middle between them. Gives the places of the two H."""
    ends = [(p[0] + U * BOND * math.cos(axis + s * HALF), p[1] + U * BOND * math.sin(axis + s * HALF)) for s in (-1, 1)]
    for q in ends:
        c.segment(p, q, width=2.4)
    elements.atom(c, p, "O", 0.75)
    for q in ends:
        elements.atom(c, q, "H", 0.5)
    return ends


@figure("p1-14-inside-or-between", size=(FULL, 2.0), kind="drawing",
        alt="Three water molecules side by side. Short thick sticks join each oxygen to its two hydrogens; they are "
            "labelled bond inside a molecule. Long dashed lines go from a hydrogen of one molecule to the oxygen of the "
            "next; they are labelled pull between two molecules.")
def inside_or_between(c):
    step = U * GAP
    spots = [(0.0, 0.0), (step, 0.0), (2 * step, 0.0)]
    hs = [water(c, p, -HALF if i % 2 == 0 else HALF) for i, p in enumerate(spots)]
    for i in range(2):
        h = hs[i][1 if i % 2 == 0 else 0]
        q = spots[i + 1]
        pull(c, (h[0] + 0.55, h[1]), (q[0] - 0.8, q[1]), width=1.6)
    c.arrow((1.0, 2.1), (1.25, 0.3), width=0.7, color="ink")
    c.text((1.0, 2.5), "bond inside a molecule")
    x = (hs[1][0][0] + 0.55 + spots[2][0] - 0.8) / 2
    c.arrow((x, 2.1), (x, 0.25), width=0.7, color=PULL)
    c.text((x, 2.5), "pull between two molecules", color=PULL)
    c.view(-3.6, 2 * step + 4.4, -3.1, 3.1)
