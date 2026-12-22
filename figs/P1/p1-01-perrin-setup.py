"""P1, Chapter 1, fig:ato-perrin-setup. The cell of Perrin from the side, and the few grains that the eye sees."""

import math
import random

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

GLASS, WATER = tint(MARK, 0.75), tint(MARK, 0.93)
DEEP, W = 3.4, 6.2                                    # the depth of 100 micrometres, and the width of what is drawn


@figure("p1-01-perrin-setup", size=(FULL, 3.4), kind="apparatus",
        alt="A flat cell of water, 100 micrometres deep, between two plates of glass. Orange grains are dense at the "
            "bottom and rare at the top. The lens of a microscope stands over the cell, and a thin band marks the only "
            "layer that is sharp. On the right a small round window shows four sharp grains.")
def setup(c):
    c.path([(0, -0.55), (W, -0.55), (W, 0), (0, 0)], closed=True, fill=GLASS, width=0.7)
    c.path([(0, 0), (W, 0), (W, DEEP), (0, DEEP)], closed=True, fill=WATER, color=None)
    c.path([(0, DEEP), (W, DEEP), (W, DEEP + 0.35), (0, DEEP + 0.35)], closed=True, fill=GLASS, width=0.7)
    band = (1.05, 1.35)
    c.path([(0, band[0]), (W, band[0]), (W, band[1]), (0, band[1])], closed=True, fill=tint(MARK, 0.55), color=None)
    rnd = random.Random(5)
    high = DEEP * 29.3 / 100
    n = 120
    for i in range(n):
        y = 0.07 - high / math.log(2) * math.log(1 - (i + 0.5) / n)
        if y < DEEP - 0.07:
            c.circle((0.1 + (W - 0.2) * rnd.random(), y), 0.055, fill=GRAIN, color=None)
    m = W / 2
    c.path([(m - 0.5, DEEP + 0.75), (m + 0.5, DEEP + 0.75), (m + 1.0, DEEP + 1.7), (m + 1.0, DEEP + 3.0),
            (m - 1.0, DEEP + 3.0), (m - 1.0, DEEP + 1.7)], closed=True, fill=tint("ink", 0.8), width=1.0)
    for s in (-1, 1):
        c.segment((m + 0.5 * s, DEEP + 0.75), (m + 0.12 * s, 1.2), color=MARK, width=0.7)
    c.text((m + 1.25, DEEP + 2.2), "microscope", pos="right")
    c.segment((-0.25, 0), (-0.25, DEEP), width=0.8)
    for y in (0, DEEP):
        c.segment((-0.37, y), (-0.13, y), width=0.8)
    c.text((-0.45, DEEP / 2), "100 µm", pos="left")
    q = (10.0, 1.9)
    c.circle(q, 1.35, fill="black", color="black")
    c.circle(q, 1.0, fill=WATER, color=None)
    for x, y in ((-0.45, 0.3), (0.3, 0.55), (0.5, -0.35), (-0.2, -0.5)):
        c.circle((q[0] + x, q[1] + y), 0.12, fill=GRAIN, color=None)
    c.text((q[0], q[1] - 1.75), "what the eye sees")
    c.text((q[0], q[1] - 2.2), "in one moment: 4 grains")
    c.arrow((W + 0.1, 1.2), (q[0] - 1.5, 1.7), color=MARK, width=0.9)
    c.text((7.45, 0.9), "sharp layer", color=MARK)
