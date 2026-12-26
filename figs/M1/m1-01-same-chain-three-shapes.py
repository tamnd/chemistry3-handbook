"""M1, Chapter 1, fig:btl-same-chain-three-shapes. A bottle, a thread and a film of one polyester, and how the chains lie in each."""

import math

import numpy as np
from _m1_01 import ONE, bottle, lines, page, panel, strand, tint

from chb.figlib import FULL, figure


@figure("m1-01-same-chain-three-shapes", size=(FULL, 3.2), kind="three-views",
        alt="Top: a bottle, a spool of thread and a roll of film. Below each a panel with chains. In the bottle they lie in two directions that cross. In the thread they all lie along the thread. In the film, seen from its edge, they lie flat in layers.")
def shapes(c):
    page(c, FULL, 3.2)
    for x in (2.3, 6.73, 11.15):
        panel(c, x - 1.95, 1.35, x + 1.95, 4.35, k=0.97)
    bottle(c, 2.3, 4.75, 1.15)
    for y in (5.1, 7.25):                                   # the spool
        c.rounded_rect(5.85, y, 7.6, y + 0.25, 0.08, fill=tint("#B08A4A", 0.4), color="ink", width=0.9)
    c.polygon([(6.1, 5.35), (7.35, 5.35), (7.35, 7.25), (6.1, 7.25)], fill=tint(ONE, 0.75), color="ink", width=0.9)
    for y in np.arange(5.45, 7.2, 0.13):
        c.segment((6.1, y), (7.35, y + 0.06), color=ONE, width=0.6)
    c.path([(7.35, 5.6), (7.9, 5.3), (8.3, 5.5), (8.7, 5.2)], color=ONE, width=1.0)
    for r in (0.85, 0.72, 0.6, 0.2):                        # the roll of film
        c.circle((10.3, 6.0), r, n=60, fill="white" if r == 0.2 else tint("#BFE0EC", 0.45), color="ink" if r in (0.85, 0.2) else "muted", width=0.9 if r in (0.85, 0.2) else 0.5)
    c.path([(10.3, 5.15), (13.0, 5.15)], color="ink", width=1.4)
    for k in range(6):
        strand(c, 0.6, 1.75 + 0.42 * k, 3.4, seed=k, wave=0.04, colour=ONE)
        strand(c, 0.75 + 0.6 * k, 1.6, 2.5, 90, seed=20 + k, wave=0.04, colour="ink")
    for k in range(11):
        strand(c, 4.95 + 0.35 * k, 1.6, 2.5, 90, seed=40 + k, wave=0.03, colour=ONE)
    dice = np.random.default_rng(5)
    for k in range(8):
        for j in range(3):
            long = 0.75 + 0.45 * dice.random()
            strand(c, 9.4 + 1.2 * j + 0.1 * dice.random(), 1.65 + 0.35 * k, min(long, 12.95 - 9.4 - 1.2 * j), seed=60 + 3 * k + j, wave=0.03, colour=ONE)
    lines(c, 2.3, 0.75, ["bottle:", "pulled in two directions"])
    lines(c, 6.73, 0.75, ["thread:", "pulled along the thread"])
    lines(c, 11.15, 0.75, ["film, from its edge:", "the chains lie flat"])
    assert math.isclose(6.73 + 1.95, 8.68)
