"""E1, Chapter 6, fig:pan-under. The skin of stainless steel, cut open."""

import random

from _e1 import page
from _e1_06 import CHROME, IRON, atom, oxide, oxygen

from chb.figlib import FULL, figure


@figure("e1-06-metal-under-its-skin", size=(0.95 * FULL, 2.35), kind="particles",
        alt="A cut through the surface of stainless steel. Below are five rows of metal atoms in order, most of them grey iron and about "
            "one in five purple chromium. On them lies a layer of red oxygen ions and metal ions, most of these purple, without neat rows. "
            "Two molecules of oxygen float in the air above.")
def under(c):
    page(c, 0.95 * FULL, 2.35)
    rng, r, right = random.Random(3), 0.2, 9.4
    for j in range(6):
        for i in range(24):
            p = (0.2 + 2 * r * (i + 0.5 * (j % 2)), 0.2 + 1.732 * r * j)
            if p[0] < right:
                atom(c, p, r, CHROME if rng.random() < 0.19 else IRON)
    oxide(c, 0, right + 0.15, 2.17, 5, 0.17, 0.82, 11)
    oxygen(c, (2.6, 4.75), 25, 0.17)
    oxygen(c, (6.3, 5.0), -50, 0.17)
    for y0, y1, words, more in ((3.75, 5.6, "air", ""), (2.1, 3.65, "the skin:", "an oxide"), (0.05, 2.0, "the steel:", "a metal")):
        c.path([(9.85, y0), (10.0, y0), (10.0, y1), (9.85, y1)], color="mutedtext", width=0.8)
        m = (y0 + y1) / 2
        c.text((10.15, m + (0.21 if more else 0)), words, pos="right", gap=0)
        if more:
            c.text((10.15, m - 0.21), more, pos="right", gap=0)
    c.text((3.0, 4.75), "oxygen of the air", pos="right")
