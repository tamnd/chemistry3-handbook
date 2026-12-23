"""S15, Chapter 3, fig:tbl-three-views-spoon. A spoon of sugar in the three views."""

from _s15 import spoon
from _s15_03 import N_A, molar, sci

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

SUGAR = molar({"C": 12, "H": 22, "O": 11})
assert f"{4.0 / SUGAR * N_A:.1e}" == "7.0e+21"
BLOCKS = ((2.3, 6.2, 12), (5.4, 6.6, -20), (8.1, 5.9, 35), (2.2, 3.6, -8), (5.0, 4.0, 28), (7.9, 3.4, -14))


@figure("s15-03-three-views-spoon", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="A spoon of sugar in three views. What you see: a teaspoon with 4.0 g of sugar. What the particles do: six blocks, each one a molecule of sugar, that stay in their places. "
            "What the symbols say: n is 0.0117 mol, and N is 7.0 times ten to the 21.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    spoon(see, 2.4, 5.0, w=7.0, colour="#B45309")
    see.text((5.0, 1.4), "4.0 g of sugar", pos="center")
    for x, y, a in BLOCKS:
        block(do, x, y, a)
    do.text((5.0, 1.9), "each block is one", pos="center")
    do.text((5.0, 0.9), "molecule of sugar", pos="center")
    symbols.label((5.0, 7.4), r"n = \frac{4.0\ \mathrm{g}}{342.3\ \mathrm{g/mol}}", pos="center")
    symbols.label((5.0, 5.2), r"= 0.0117\ \mathrm{mol}", pos="center")
    symbols.label((5.0, 3.2), r"N = " + sci(4.0 / SUGAR * N_A, 2), pos="center")
    symbols.label((5.0, 1.4), r"\mathrm{C_{12}H_{22}O_{11}}", pos="center")


def block(c, x, y, turn, w=1.15, h=0.75):
    """A molecule of sugar as one block with its middle at (x, y)."""
    import math
    s, k = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    c.path([(x + u * k - v * s, y + u * s + v * k) for u, v in ((-w, -h), (w, -h), (w, h), (-w, h))], closed=True, width=0.9, fill=tint("#B45309", 0.78))
