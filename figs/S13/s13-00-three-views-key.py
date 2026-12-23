"""S13, How to use this book, fig:s13-three-views-key. A copper wire in the three views."""

import math

from _s13 import nucleus, shells
from _s13_cards import card
from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COPPER, DARK = "#C2703D", "#7C3F1D"
RINGS = (2, 8, 18, 1)
assert sum(RINGS) == card("Cu").Z == 29


@figure("s13-00-three-views-key", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Copper in three views. What you see: a coil of red-brown wire. What the particles are: one atom of copper with a heap of protons and "
            "neutrons in the middle and 29 electrons on four rings, 2, 8, 18 and 1. What the symbols say: Cu, the sign with the mass number 63 and "
            "the proton number 29, the shells 2, 8, 18, 1, and the mass 63.546 of the table.")
def key(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    for k in range(7):
        x = 2.6 + 0.8 * k
        see.path([(x + 0.55 * math.cos(math.radians(a)) + 0.8 * a / 360, 5.7 + 1.9 * math.sin(math.radians(a))) for a in range(-90, 271, 10)], color=DARK, width=4.2)
        see.path([(x + 0.55 * math.cos(math.radians(a)) + 0.8 * a / 360, 5.7 + 1.9 * math.sin(math.radians(a))) for a in range(-90, 271, 10)], color=COPPER, width=2.6)
    see.text((5.0, 1.2), "a camera can show it", size="footnotesize")
    nucleus(do, 5.0, 5.4, 29, 34, r=0.105)
    shells(do, 5.0, 5.4, RINGS, first=1.35, step=0.72, r=0.13)
    do.text((5.0, 1.2), "one atom, drawn", size="footnotesize")
    symbols.label((5.0, 7.9), r"\mathrm{Cu}", pos="center", size="large")
    symbols.label((5.0, 6.35), r"{}^{63}_{29}\mathrm{Cu}", pos="center", size="large")
    symbols.label((5.0, 4.7), r"2,\ 8,\ 18,\ 1", pos="center")
    symbols.label((5.0, 3.3), f"{card('Cu').mass:.3f}", pos="center")
    symbols.text((5.0, 1.2), "four short signs", size="footnotesize")
