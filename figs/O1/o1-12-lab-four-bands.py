"""O1, Chapter 12, fig:rad-lab-places. The home lab: four places for four bands each, and what each place has."""

import math

import numpy as np
from _o1_12 import WARM, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

H = 2.35
XS = (3.6, 6.1, 8.6, 11.1)
ROWS = (("light", (1, 0, 0, 0)), ("warm by day", (1, 1, 0, 0)), ("fresh air", (1, 1, 1, 0)))


def loops(c, x, y, s=1.0):
    """Four bands that lie flat, none of them stretched."""
    t = np.linspace(0, 2 * math.pi, 60)
    for i in range(4):
        u, v = x + s * (0.42 if i % 2 else -0.42), y + s * (0.36 if i < 2 else -0.36)
        c.path([(u + s * (0.31 + 0.02 * math.cos(3 * a + i)) * math.cos(a), v + s * 0.23 * math.sin(a)) for a in t], color=WARM, width=2.4)


@figure("o1-12-lab-four-bands", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four places with four rubber bands each. On the sill of a sunny window: four bands lie open, and four lie beside them under a sheet "
            "of paper. In a dark drawer: four bands lie open, and four are in a closed jar. Only the first place has light. The first two are "
            "warm by day. The jar has no fresh air.")
def lab_four_bands(c):
    page(c, FULL, H)
    # the sill and the drawer
    c.rounded_rect(2.3, 3.0, 7.35, 5.75, 0.1, fill="#FEF6D8", color="muted", width=0.8, layer=BACK)
    c.rounded_rect(7.5, 3.0, 12.4, 5.75, 0.1, fill="#D3D8DF", color="muted", width=0.8, layer=BACK)
    words(c, 4.85, 5.45, "sill of a sunny window")
    words(c, 9.85, 5.45, "dark drawer")
    c.circle((0.75, 5.05), 0.42, fill="#F5C542", color="#B45309", width=0.9)
    for a in (-2, -27, -52):
        r = math.radians(a)
        c.path([(0.75 + 0.6 * math.cos(r), 5.05 + 0.6 * math.sin(r)), (0.75 + 1.3 * math.cos(r), 5.05 + 1.3 * math.sin(r))], color="#B45309", width=1.0, arrow="->")
    for x in XS:
        loops(c, x, 4.05)
    x = XS[1]
    c.polygon([(x - 1.0, 3.3), (x + 1.0, 3.3), (x + 1.0, 4.8), (x - 1.0, 4.8)], fill=tint("#A16207", 0.55), color="#6B430A", width=0.8, opacity=0.86)
    x = XS[3]
    c.rounded_rect(x - 0.98, 3.25, x + 0.98, 4.82, 0.12, fill=None, color="#1D4ED8", width=1.2)
    c.polygon([(x - 0.8, 4.82), (x + 0.8, 4.82), (x + 0.8, 5.02), (x - 0.8, 5.02)], fill="#1D4ED8", color="#1D4ED8", width=0.6)
    for x, name in zip(XS, ("sun", "under paper", "drawer", "jar")):
        words(c, x, 2.6, name, "accent")
    for k, (what, has) in enumerate(ROWS):
        y = 1.85 - 0.62 * k
        c.segment((0.3, y + 0.31), (12.4, y + 0.31), color="#D3D8DF", width=0.6)
        words(c, 0.35, y, what, pos="right")
        for x, yes in zip(XS, has):
            words(c, x, y, "yes" if yes else "no", "ink" if yes else "mutedtext")
