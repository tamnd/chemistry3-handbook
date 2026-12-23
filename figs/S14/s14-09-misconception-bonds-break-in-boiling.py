"""S14, Chapter 9, fig:gec-lid. Two ideas about the bubbles of boiling water, and what the lid says."""

import math

from _s14_09 import HOT, tick

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

BLUE = "#0F6868"
# What is in the glass: the same atoms on both sides.
GASES, STEAM = {"H2": 4, "O2": 2}, {"H2O": 4}
assert ch.conserved(GASES, STEAM)
COLOURS = "real"
PLACES = ((-0.75, 0.62), (0.72, 0.7), (-0.1, -0.05), (0.85, -0.62), (-0.85, -0.55), (0.1, -1.0))


@figure("s14-09-misconception-bonds-break-in-boiling", size=(FULL, 2.35), panels=2, kind="drawing",
        alt="Two pots of boiling water with a lid. (a) If the bonds broke: a bubble holds four hydrogen and two oxygen molecules, the lid is dry, and a cross says that "
            "this is wrong. (b) If whole molecules leave: a bubble holds four water molecules, drops hang under the lid, and a tick says that this is right.")
def lid(*panels):
    for c, wet, words in zip(panels, (False, True), ("if the bonds broke: a dry lid", "whole molecules: a wet lid"), strict=True):
        c.caption = words
        c.fixed = 1.0
        c.view(0, 6.4, 0, 5.1)
        water = tint(BLUE, 0.82)
        c.path([(0.4, 3.1), (0.4, 0.75), (3.4, 0.75), (3.4, 3.1)], color=None, closed=True, fill=water, layer=BACK)
        c.path([(0.4 + 3.0 * k / 40, 3.1 + 0.06 * math.sin(0.95 * k)) for k in range(41)], color=BLUE, width=0.8)
        c.path([(0.4, 4.0), (0.4, 0.75), (3.4, 0.75), (3.4, 4.0)], width=1.5)
        c.path([(0.2, 4.0), (3.6, 4.0), (3.1, 4.35), (0.7, 4.35)], closed=True, fill="light", width=1.0)
        c.circle((1.9, 4.5), 0.15, fill="light", width=0.9)
        c.polygon([(0.1, 0.25), (3.7, 0.25), (3.7, 0.6), (0.1, 0.6)], fill=tint(HOT, 0.4), width=0.8)
        for x, y, r in ((0.9, 1.2, 0.14), (1.6, 1.1, 0.15), (2.5, 1.25, 0.16), (1.2, 1.9, 0.22), (1.0, 2.7, 0.2), (2.0, 2.65, 0.24)):
            c.circle((x, y), r, color=BLUE, width=0.8, fill="white")
        c.circle((2.75, 2.1), 0.3, color=BLUE, width=0.9, fill="white")
        far, r = (4.85, 2.3), 1.42
        for s in (1, -1):
            c.segment((2.75, 2.1 + 0.3 * s), (far[0] - r * math.cos(1.25), far[1] + s * r * math.sin(1.25)), color="muted", width=0.6)
        c.circle(far, r, fill="white", color=BLUE, width=1.0)
        inside = [s for s, n in (STEAM if wet else GASES).items() for _ in range(n)]
        for (x, y), s, a in zip(PLACES, inside, (20, 130, 75, 0, 160, 40), strict=False):
            ch.molecule(c, (far[0] + 0.88 * x, far[1] + 0.88 * y), s, r=0.25, turn=a, show="none")
        if wet:
            for x in (0.8, 1.35, 1.9, 2.5, 3.0):
                c.path([(x - 0.11, 3.97), (x - 0.08, 3.76), (x, 3.68), (x + 0.08, 3.76), (x + 0.11, 3.97)], color=BLUE, width=0.8, closed=True, fill=water)
        tick(c, (4.85, 4.45), wet)
