"""M1, Chapter 1, fig:btl-straight-and-branched. Polyethylene with straight and with branched chains."""

import math

import numpy as np
from _m1_01 import ONE, TWO, page, panel, strand, triangle, words

from chb.figlib import FULL, figure


@figure("m1-01-straight-and-branched", size=(FULL, 1.95), kind="particles",
        alt="Left ten chains lie straight and close together: HDPE with the number 2 and 0.96 grams per cubic centimetre. Right five chains with side branches lie far apart: LDPE with the number 4 and 0.92 grams per cubic centimetre.")
def two(c):
    page(c, FULL, 1.95)
    panel(c, 0.3, 1.25, 6.5, 4.75, k=0.97)
    panel(c, 6.95, 1.25, 13.15, 4.75, k=0.97)
    for k in range(10):
        strand(c, 0.6, 1.55 + 0.32 * k, 5.6, seed=k, wave=0.03, colour=ONE, width=1.3)
    dice = np.random.default_rng(3)
    for k in range(5):
        p = strand(c, 7.25, 1.72 + 0.64 * k, 5.6, seed=30 + k, wave=0.05, colour=TWO, width=1.3)
        for j in range(4):
            x, y = p[4 + 9 * j + int(dice.integers(0, 4))]
            side = 1 if (j + k) % 2 else -1
            a = math.radians(side * float(dice.uniform(50, 75)))
            c.path([(x, y), (x + 0.2 * math.cos(a), y + 0.2 * math.sin(a)), (x + 0.42, y + side * 0.24)], color=TWO, width=1.1)
    for x, n, t, colour in ((1.2, "2", "HDPE, 0.96 g/cm³", ONE), (7.85, "4", "LDPE, 0.92 g/cm³", TWO)):
        triangle(c, x, 0.5, 0.42, n, colour=colour, width=1.4)
        words(c, x + 0.75, 0.5, t, colour, pos="right")
