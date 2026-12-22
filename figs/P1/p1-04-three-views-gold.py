"""P1, Chapter 4, fig:nuc-three-views-gold. Gold leaf in three views: the leaf, its atoms, and the symbol of the atom."""

import math

from _p1_04 import GOLD, METAL, NEG, POS, nucleus

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch


@figure("p1-04-three-views-gold", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of gold leaf. What you see: a thin yellow leaf held by tweezers. What the particles do: gold atoms side by side, "
            "each a pale round cloud with a dot in the middle. What the symbols say: gold with the mass number 197 and the "
            "atomic number 79, that is 79 protons, 118 neutrons and 79 electrons.")
def three_views_gold(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)
    # a leaf in a pair of tweezers
    leaf = [(2.0, 2.0), (4.4, 1.5), (7.2, 1.9), (8.5, 3.2), (8.1, 5.4), (6.3, 6.3), (4.2, 5.9), (2.3, 6.4), (1.4, 4.4)]
    see.curve([*leaf, leaf[0]], color=GOLD, width=1.0, fill=tint(GOLD, 0.45))
    for a, b, d in (((2.6, 3.0), (5.0, 3.6), (7.4, 2.9)), ((2.4, 4.9), (4.4, 4.5), (6.6, 5.2)), ((4.6, 2.2), (5.6, 3.0), (7.6, 4.2))):
        see.curve([a, b, d], color=tint(GOLD, 0.1), width=0.8)
    for y in (0.0, 0.5):
        see.polygon([(6.9, 5.2 + y), (9.7, 8.9 + y), (9.4, 9.2 + y), (6.8, 5.35 + y)], color="ink", width=0.6, fill=tint(METAL, 0.5))
    see.text((3.6, 8.6), "gold leaf", pos="center")
    # the atoms: a layer of a crystal, each atom touches six others
    r = 1.3
    for j in range(4):
        for i in range(3):
            x, y = 1.75 + 2 * r * i + (r if j % 2 else 0), 1.8 + r * math.sqrt(3) * j
            do.circle((x, y), r, color=tint(NEG, 0.3), width=0.6, fill=tint(NEG, 0.82), layer=BACK)
            do.circle((x, y), 0.13, color=None, fill=POS)
    # the symbol
    symbols.label((5, 8.3), r"{}^{197}_{\ 79}\mathrm{Au}", pos="center", size="Large")
    nucleus(symbols, (2.6, 5.1), 1, 0, 0.42)
    symbols.text((3.4, 5.1), "79 protons", pos="right", gap=0)
    nucleus(symbols, (2.6, 3.4), 0, 1, 0.42)
    symbols.text((3.4, 3.4), "118 neutrons", pos="right", gap=0)
    symbols.circle((2.6, 1.7), 0.2, color="ink", width=0.4, fill=NEG)
    symbols.text((3.4, 1.7), "79 electrons", pos="right", gap=0)
