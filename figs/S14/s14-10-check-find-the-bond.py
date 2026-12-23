"""S14, Chapter 10, fig:ice-check-find-the-bond. Ethanol and two molecules of water with five lines, of which two are hydrogen bonds."""

import numpy as np
from _s14 import MARK, page
from _s14_06 import flat
from _s14_10 import dots, step

from chb.figlib import FULL, figure


def name(c, p, letter):
    c.circle(p, 0.23, fill="white", color=MARK, width=1.0)
    c.text(p, letter, size="small", color=MARK)


@figure("s14-10-check-find-the-bond", size=(FULL, 2.9), kind="drawing",
        alt="A Lewis picture of ethanol between two molecules of water. Line a is dotted, from an H of the upper water to the O of ethanol. Line b is dotted, from an H on carbon to "
            "the O of the upper water. Line c is dotted, between an H of ethanol and an H of the lower water. Line d is the full line between O and H in the lower water. Line e is "
            "dotted, from the H on the O of ethanol to the O of the lower water.")
def find(c):
    page(c, FULL, 2.9)
    k = 1.15
    # ethanol: C C O H, and the H on both carbon atoms
    e = flat(c, (3.2, 3.1), [("C", 0, 0), ("C", 1, 0), ("O", 2, 0), ("H", 2.75, -0.66), ("H", -1, 0), ("H", 0, 1), ("H", 0, -1), ("H", 1, 1), ("H", 1, -1)],
             [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1), (1, 7, 1), (1, 8, 1)], [(2, 60), (2, -115)], bond=k)
    # the upper water: one H above the O of ethanol
    up = flat(c, (5.35, 6.35), [("O", 0, 0), ("H", 0.62, -0.79), ("H", -1.0, 0.1)], [(0, 1, 1), (0, 2, 1)], [(0, 95), (0, -110)], bond=k)
    # the lower water: its O waits for the H of ethanol, and one H turns to an H on carbon
    low = flat(c, (8.9, 1.15), [("O", 0, 0), ("H", 1.0, 0.1), ("H", -1.0, 0.05)], [(0, 1, 1), (0, 2, 1)], [(0, 130), (0, -90)], bond=k)

    def link(p, q, letter, a=0.24, b=0.24, side=0.42):
        p, q = np.asarray(p, float), np.asarray(q, float)
        u = (q - p) / np.linalg.norm(q - p)
        dots(c, p + a * u, q - b * u, r=0.05, gap=0.17)
        name(c, (p + q) / 2 + side * np.array([-u[1], u[0]]), letter)

    link(up[1], e[2], "a", b=0.42, side=0.42)
    link(e[7], step(up[0], -110, 0.3), "b", b=0.16, side=0.42)
    link(e[8], low[2], "c", side=-0.42)
    link(e[3], step(low[0], 130, 0.3), "e", b=0.16, side=0.42)
    name(c, (low[0] + low[1]) / 2 + (0.06, 0.42), "d")
    c.text((1.2, 4.75), "ethanol", size="small")
    c.text((3.1, 6.45), "water", size="small")
    c.text((11.1, 1.2), "water", size="small")
