"""F1, Chapter 8, fig:vec-water-three-views. Water as a drop, as a molecule with two arrows, and as two lines of numbers."""

from _f1_08 import FIRST, H1, H2, HEAVY, SECOND, O, drop, nucleus

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f1-08-water-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of water. What you see: a drop that hangs. What the particles do: one bent molecule with an arrow from the "
            "oxygen to each hydrogen. What the symbols say: the first arrow is minus 0.757, minus 0.587, 0, and the second one is "
            "0.757, minus 0.587, 0, in angstrom.")
def water_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.segment((2.5, 8.1), (7.5, 8.1), color="muted", width=3.0)
    see.segment((5, 8.1), (5, 7.2), color="muted", width=0.8)
    drop(see, (5, 4.6), 2.0)
    k = 3.9
    o, h1, h2 = ((5 + k * p[0], 5.6 + k * p[1]) for p in (O, H1, H2))
    for p, symbol, side in ((o, "O", "above"), (h1, "H", "below"), (h2, "H", "below")):
        nucleus(do, p, symbol, 2.6)
        do.label(p, r"\mathrm{" + symbol + "}", pos=side, gap=12)
    do.arrow(o, h1, color=FIRST, width=HEAVY)
    do.arrow(o, h2, color=SECOND, width=HEAVY)
    do.text((5, 1.0), "two bonds, two arrows", pos="center")
    symbols.text((5, 6.2), "(−0.757, −0.587, 0) Å", pos="center", color=FIRST)
    symbols.text((5, 4.2), "(0.757, −0.587, 0) Å", pos="center", color=SECOND)
