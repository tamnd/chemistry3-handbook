"""E1, Chapter 2, fig:hai-water-opens. Straight, wet, wound and dried, and after moist air: where the hydrogen bonds are."""

import math

from _e1 import WATER, page
from _e1_02 import STRUT, tint

from _e1_01 import h2o
from chb.figlib import FULL, figure

CHAIN = "#92602F"


def pair(c, x, y, bend, bars, slide=0.0, wet=0):
    """Two chains side by side, seen as two arcs. bend is their angle in degrees, bars the number of closed hydrogen bonds."""
    long, gap, n = 2.45, 0.62, 7
    if bend:
        r = long / math.radians(bend)
        o = (x, y - r)
        spot = lambda t, d: (o[0] + (r + d) * math.sin(math.radians(bend) * (t - 0.5)), o[1] + (r + d) * math.cos(math.radians(bend) * (t - 0.5)))
    else:
        spot = lambda t, d: (x + long * (t - 0.5), y + d)
    for d in (gap / 2, -gap / 2):
        c.path([spot(k / 30, d) for k in range(31)], color=CHAIN, width=3.2)
        for k in range(n):                              # marks at equal steps on each chain show how far it slid
            t = (k + 0.5) / n + (slide if d > 0 else 0)
            if 0 <= t <= 1:
                c.circle(spot(t, d), 0.07, color=CHAIN, width=0.7, fill="white")
    for k in range(n):
        if k in bars:
            c.path([spot((k + 0.5) / n, -gap / 2 + 0.1), spot((k + 0.5) / n, gap / 2 - 0.1)], color="ink", width=2.4)
        elif wet:
            h2o(c, spot((k + 0.5) / n, 0.0), turn=50 * k, r=0.1, bond=0.14)


@figure("e1-02-water-opens-water-closes", size=(FULL, 1.75), kind="particles",
        alt="Four pictures of two chains. Dry and straight: seven bars between them. Wet and wound: the chains are bent, one has slid, and water molecules sit where "
            "the bars were. Dry: the chains are bent and have bars again. In moist air: two bars are left, and the chains are nearly straight.")
def opens(c):
    page(c, FULL, 1.75)
    every = set(range(7))
    for k, (words, more, bend, bars, slide, wet) in enumerate((("dry", "straight", 0, every, 0, 0), ("wet", "wound", 95, (), 0.07, 1), ("dry again", "a curl", 95, every, 0.07, 0), ("moist air", "nearly straight", 28, (1, 5), 0.02, 1))):
        x = 1.65 + 3.38 * k
        c.rounded_rect(x - 1.38, 1.5, x + 1.38, 4.25, 0.15, color=None, fill=tint(WATER, 0.8 if wet else 0.96))
        pair(c, x, 2.95 if bend < 50 else 3.35, bend, bars, slide, wet)
        c.text((x, 1.05), STRUT + words)
        c.text((x, 0.55), STRUT + more, color="mutedtext")
        if k < 3:
            c.arrow((x + 1.44, 2.9), (x + 1.95, 2.9), color="ink", width=1.4)
