"""M1, Chapter 10: equilibrium of the cap."""

import numpy as np
from _m1_10 import ONE, RADICAL, THREE, lines, page, strand, tip, words

from chb.figlib import FULL, figure


H = 2.5


@figure("m1-10-equilibrium-of-the-cap", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="An energy curve with a deep valley at the left, where the chain has its cap, a long way up, a tiny hill and a high shallow valley at the right, where the chain is open "
            "and the cap is free.")
def valley(c):
    page(c, FULL, H)
    c.path([(1.0, 0.9), (1.0, 5.9)], color="ink", width=1.0, arrow="->")
    words(c, 1.2, 5.95, "energy", pos="right")

    def step(t):
        return t * t * (3 - 2 * t)

    def y(x):
        if x < 6.6:
            return 1.5 + 3.35 * step((x - 2.9) / 3.7) if x > 2.9 else 1.5
        return 4.85 - 0.3 * step((x - 6.6) / 1.1) if x < 7.7 else 4.55
    c.path([(x, y(x)) for x in np.linspace(1.5, 9.4, 160)], color=ONE, width=1.9)
    c.segment((2.2, 4.55), (7.7, 4.55), color="light", width=0.8)
    c.path([(2.2, 1.62), (2.2, 4.8)], color=RADICAL, width=1.0, arrow="->")
    lines(c, 2.4, 3.6, ("one weak", "bond breaks"), RADICAL, "right")
    c.path([(9.0, 4.85), (6.7, 5.15)], color=THREE, width=1.0, arrow="->")
    words(c, 9.15, 5.0, "back: nearly no hill", THREE, "right")
    p = strand(c, 1.6, 1.0, 5, "cap", start=False)
    words(c, p[0] + 0.35, 1.0, "asleep: nearly all", pos="right")
    p = strand(c, 7.6, 4.0, 5, "one", start=False)
    tip(c, (p[0] + 0.75, 4.0), "cap")
    words(c, p[0] + 1.1, 4.0, "awake: few", pos="right")
