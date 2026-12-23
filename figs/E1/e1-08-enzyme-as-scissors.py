"""E1, Chapter 8, fig:lau-scissors. An enzyme and a protein chain in four moments: near, held, cut, free."""

import math

from _e1 import page
from _e1_08 import STRUT, beads, enzyme, frame

from chb.figlib import FULL, figure

N = 13
TITLES = ("a chain comes near", "the cleft holds it", "water cuts it here", "the cleft is free")


@figure("e1-08-enzyme-as-scissors", size=(FULL, 1.75), kind="particles",
        alt="Four pictures. A ball with a cleft and a chain of 13 beads above it. The chain bends into the cleft. The chain is in two pieces of 6 and 7 beads. The "
            "pieces drift away, and the ball with its cleft is the same as at the start.")
def scissors(c):
    page(c, FULL, 1.75)
    for k, t in enumerate(TITLES):
        x0 = 0.05 + 3.36 * k
        frame(c, x0, 0.1, x0 + 3.25, 3.7, t, k + 1)
        enzyme(c, (x0 + 1.62, 1.15), 0.85)
        xs = [x0 + 0.27 + 2.72 * i / (N - 1) for i in range(N)]
        if k == 0:
            pts = [(x, 2.95 + 0.16 * math.sin(1.1 * i)) for i, x in enumerate(xs)]
            beads(c, pts)
            continue
        dip = [(x, 2.25 - 0.72 * math.exp(-((i - 6) / 1.35) ** 2)) for i, x in enumerate(xs)]
        if k == 1:
            beads(c, dip)
        if k == 2:
            for part, s in ((dip[:6], -1), (dip[6:], 1)):
                beads(c, [(x + 0.07 * s, y + 0.12 * (s > 0)) for x, y in part])
        if k == 3:
            beads(c, [(x0 + 0.27 + 0.2 * i, 2.5 + 0.1 * i + 0.1 * math.sin(1.4 * i)) for i in range(6)])
            beads(c, [(x0 + 1.85 + 0.19 * i, 3.2 - 0.1 * i + 0.1 * math.sin(1.3 * i)) for i in range(7)])
    c.text((5.03, 0.75), STRUT + "enzyme")
