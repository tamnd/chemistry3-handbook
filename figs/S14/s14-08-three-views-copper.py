"""S14, Chapter 8, fig:met-three-views-copper. Copper: the wire, a tiny part of one layer, and the symbol."""

import numpy as np
from _s14_08 import STRUT, packed, pool

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("s14-08-three-views-copper", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of copper. What you see: a piece of brown wire in soft waves. What the particles do: rows of red cores with a plus, and small blue electrons "
            "at random places between them. What the symbols say: Cu(s), atoms side by side and no molecule.")
def three_views_copper(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    t = np.linspace(0, 1, 90)
    way = np.stack([0.9 + 8.2 * t, 4.8 + 2.3 * np.sin(4 * np.pi * t) * (1 - 0.35 * t)], axis=1)
    for colour, width in (("#7A4320", 9.0), ("#B87333", 7.6), ("#E8BE98", 1.6)):
        see.path(way, color=colour, width=width, smooth=True)
    pool(do, (0.6, 0.7, 9.4, 8.9), packed(1.5, 1.75, 4, 4, 2.0), 16, r=0.52, re=0.22, seed=5, gap=0.25, round_=0.4)
    symbols.label((5, 7.4), r"\mathrm{Cu(s)}", pos="center", size="large")
    for y, words in ((5.2, "atom beside"), (4.1, "atom,"), (3.0, "no molecule")):
        symbols.text((5, y), STRUT + words)
