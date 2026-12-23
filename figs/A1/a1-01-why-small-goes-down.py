"""A1, Chapter 1, fig:qst-sift. A small grain falls through a hole that opens between large ones."""

import math

from _a1 import ANALYTE, STRUT, page
from _a1_01 import EDGE

from chb.figlib import FULL, figure

R, S, G = 0.5, 0.2, 0.5 * math.sqrt(3)
# The middles of the large grains in a box 4 wide, and of the small one, at three moments.
FLOOR = [(0.5 + i, 0.5) for i in range(4)]
APART = [(0.8, 1.46), (2.22, 1.47), (3.22, 1.47), (2.72, 2.34)]
MOMENTS = (([*FLOOR, (1.0, 0.5 + G), (2.0, 0.5 + G), (3.0, 0.5 + G), (0.5, 0.5 + 2 * G), (2.5, 0.5 + 2 * G)], (1.5, 1.86), "no hole is wide enough"),
           ([*FLOOR, *APART, (0.5, 2.42)], (1.51, 1.62), "a shake opens a hole"), ([*FLOOR, *APART, (1.51, 2.18)], (1.51, 1.2), "a large one shuts it"))
for big, small, _ in MOMENTS:
    for i, p in enumerate(big):
        assert all(math.dist(p, q) >= 2 * R - 0.012 for q in big[:i]), (p, big[:i])
        assert math.dist(p, small) >= R + S - 0.03, (p, small, math.dist(p, small))


@figure("a1-01-why-small-goes-down", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three boxes with large yellow grains and one small blue one. First the small one lies on top of two large ones that touch. Then a shake moves the "
            "two apart, and the small one is in the hole between them. Last it lies one layer deeper, and a large one lies over the hole.")
def sift(c):
    page(c, FULL, 1.75)
    for k, (big, small, words) in enumerate(MOMENTS):
        x0, y0 = 0.35 + 4.55 * k, 0.75
        c.path([(x0 - 0.03, y0 + 3.1), (x0 - 0.03, y0 - 0.03), (x0 + 4.03, y0 - 0.03), (x0 + 4.03, y0 + 3.1)], color="ink", width=1.3)
        for x, y in big:
            c.circle((x0 + x, y0 + y), R - 0.01, n=50, fill="#EBD48E", color=EDGE, width=0.8)
        c.circle((x0 + small[0], y0 + small[1]), S, n=30, fill=ANALYTE, color="#0B1F5C", width=0.8)
        c.text((x0 + 2, 0.32), STRUT + words)
        if k == 1:
            c.arrow((x0 + small[0], y0 + 2.75), (x0 + small[0], y0 + 1.95), color=ANALYTE, width=1.2)
            for a, s in ((0.8, -1), (2.22, 1)):
                c.arrow((x0 + a, y0 + 1.465), (x0 + a + 0.38 * s, y0 + 1.465), color="ink", width=1.0)
