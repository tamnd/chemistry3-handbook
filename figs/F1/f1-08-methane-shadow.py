"""F1, Chapter 8, fig:vec-methane-shadow. Methane in its cube, from the side and from the front."""

import itertools

import numpy as np
from _f1_08 import CORNERS, FIRST, Stage, between

from chb.figlib import FULL, figure

FLAT = [p[:2] for p in CORNERS]
assert sorted({round(between(p, q)) for p, q in itertools.combinations(FLAT, 2)}) == [90, 180]


@figure("f1-08-methane-shadow", size=(FULL, 2.6), panels=2, kind="molecule-3d",
        alt="Left: methane in a cube, seen from the side, with hydrogen atoms at four corners. Right: the same cube seen from the front. "
            "The hydrogen atoms stand at the four corners of a square, and the bonds make a cross.")
def methane_shadow(side, front):
    for c, turn, tilt, words in ((side, 28, 16, "from the side"), (front, 0, 0, "from the front: a cross, 90°")):
        s = Stage(c, turn=turn, tilt=tilt, scale=1.08)
        for p, q in itertools.combinations(itertools.product((-1, 1), repeat=3), 2):
            if sum(i != j for i, j in zip(p, q, strict=True)) == 1:
                s.line(p, q, color="muted", width=0.8, lift=-3)
        for p in CORNERS:
            s.line((0, 0, 0), p, color="ink", width=2.2)
            s.ball(p, "H", 0.27, lift=0.3)
        s.ball((0, 0, 0), "C", 0.33, lift=0.3)
        s.show()
        for p in CORNERS:
            if p[2] > 0:
                c.circle(s.at(p), 0.29, color=FIRST, width=2.2)
        c.view(-1.95, 1.95, -1.75, 1.75)
        c.caption = words
