"""B3, Chapter 3, fig:pkg-strip. The strip of the lab with its middle line, its two edges and the tape, and the rings after the cut: free, linked once, linked twice, and one long ring."""

import math

import numpy as np
from _b3 import EDGE, page
from _b3_01 import lines, words
from _b3_03 import BLUE, PAPER, RED, tangle
from chb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 400, endpoint=False) + 0.01


def oval(x, a, b, z):
    return np.stack([x + a * np.cos(T), b * np.sin(T), z(T)], axis=1)


@figure("b3-03-strip-with-a-turn", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Above: a long strip with a red upper edge, a blue lower edge, a dashed line along its middle and a piece of tape at its right end. Below: after the cut, no turn gives two free rings, one turn gives two rings linked once, two turns give two rings linked twice, and half a turn gives one ring that is twice as long and changes from red to blue.")
def strip(c):
    page(c, FULL, 2.6)
    x0, x1, y0, y1 = 0.7, 12.2, 5.3, 6.1
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=PAPER, color=EDGE, width=0.6)
    c.polygon([(x1 - 0.3, y0 - 0.04), (x1 + 0.55, y0 - 0.04), (x1 + 0.55, y1 + 0.04), (x1 - 0.3, y1 + 0.04)], fill="#DCE6EF", color="#9FB3C8", width=0.7)
    c.segment((x0, y1), (x1, y1), color=RED, width=2.2)
    c.segment((x0, y0), (x1, y0), color=BLUE, width=2.2)
    c.segment((x0, 5.7), (x1 - 0.3, 5.7), color=EDGE, width=0.9, dash="dashed")
    words(c, 3.4, 5.02, "blue edge", colour=BLUE)
    words(c, 3.4, 6.36, "red edge", colour=RED)
    words(c, 7.4, 5.02, "cut along the dashed line")
    words(c, 12.3, 5.02, "tape")
    y = 2.9
    for x, one, two, n, rows in (
        (1.7, oval(0, 1.15, 0.36, lambda t: 0 * t), None, 0, ("no turn:", "two free rings")),
        (5.05, oval(-0.45, 0.85, 0.85, lambda t: 0 * t), oval(0.45, 0.85, 0.85, np.sin), 2, ("one turn:", "linked once")),
        (8.4, oval(0, 1.3, 0.6, lambda t: 0 * t), oval(0, 0.6, 1.15, lambda t: -np.sin(2 * t)), 4, ("two turns:", "linked twice"))):
        def at(p, x=x):
            return x + p[0], y + p[1]
        if two is None:
            for ink, s in ((RED, 0.55), (BLUE, -0.55)):
                tangle(c, [(one, ink)], lambda p, s=s: (x + p[0], y + s + p[1]), width=2.6)
        elif len(tangle(c, [(one, RED), (two, BLUE)], at, width=2.6)) != n:
            raise ValueError(rows)
        lines(c, x, 1.0, rows)
    x, m = 11.75, 60
    for k in range(m):
        a, b = 2 * math.pi * k / m, 2 * math.pi * (k + 1) / m
        c.segment((x + 1.45 * math.cos(a), y + 1.1 * math.sin(a)), (x + 1.45 * math.cos(b), y + 1.1 * math.sin(b)), color=RED if k < m / 2 else BLUE, width=2.6)
    lines(c, x, 1.0, ("half a turn:", "one long ring"))
