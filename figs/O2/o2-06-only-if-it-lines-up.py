"""O2, Chapter 6, fig:alp-lines-up. Two views along the bond from the alpha carbon to C=O."""

import math

import numpy as np
from _o2 import CENTRE, IN, WRONG, cross, hook, page
from _o2_01 import GREY, ink, petal, say

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-06-only-if-it-lines-up", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Two views along the bond from the alpha carbon to C=O. The plane of C=O is a dashed line, with O at the right. The two lobes of the pi cloud stand above and below it. "
            "Left, the C-H bond stands up, its lobe lies over the upper lobe of the pi cloud, and a green hook marks it. Right, the C-H bond lies in the plane, far from both lobes, and a red cross marks it.")
def lines(c):
    page(c, FULL, H)
    y, r = 3.0, 0.5
    for x, turn, good in ((3.3, 90, True), (10.1, 180, False)):
        c.segment((x - 2.3 if good else x - 1.7, y), (x + 1.6, y), color=GREY, width=0.7, dash="dashed")
        for s in (1, -1):
            petal(c, (x, y), (x + 0.0, y + 2.25 * s), 0.72, CENTRE)
        for d in (-0.05, 0.05):
            c.segment((x + r, y + d), (x + 1.6, y + d), color="ink", width=1.0)
        c.label((x + 1.83, y), "\\mathrm{O}", pos="center", color=ink("O"))
        c.circle((x, y), r, color="ink", width=1.1, fill="white")
        u = np.array([math.cos(math.radians(turn)), math.sin(math.radians(turn))])
        petal(c, (x, y) + 0.05 * u, (x, y) + 1.75 * u, 0.4, IN)
        for a in (120, -120):
            w = np.array([math.cos(math.radians(turn + a)), math.sin(math.radians(turn + a))])
            c.segment((x, y), (x, y) + 1.15 * w, color="muted", width=1.6)
        c.segment((x, y), (x, y) + 1.62 * u, color=IN, width=1.8)
        c.label((x, y) + 1.98 * u, "\\mathrm{H}", pos="center", color=IN)
        (hook if good else cross)(c, x - 2.0, 5.3, 0.22)
        say(c, x, 0.3, "stands up: the pair can flow in" if good else "in the plane: the pair stays", CENTRE if good else WRONG)
    say(c, 6.7, 4.9, r"$\pi$ cloud of C=O", CENTRE)
    c.segment((5.65, 4.8), (3.95, 4.65), color="muted", width=0.6)
    c.segment((7.75, 4.8), (9.45, 4.65), color="muted", width=0.6)
