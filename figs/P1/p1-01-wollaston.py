"""P1, Chapter 1, fig:ato-wollaston. Two fresh grains and four heated grains of soda give the same gas."""

import math

from _p1_01 import MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

MERCURY = tint("ink", 0.62)
BORE, TOP, LEVEL = 0.55, 7.4, 1.5
MOLAR = 22.990 + 1.008 + 12.011 + 3 * 15.999                # g/mol, NaHCO3
ML = 2 * 0.06479891 / MOLAR * 24790                         # two grains, a gas at 25 degrees and 1 bar
assert round(ML) == 38
GAS = 3.4                                                   # the length of the gas in the drawing


def spoon(c, x, y, n, colour):
    """n small heaps of powder, one for each grain of mass."""
    for k in range(n):
        q = x + 0.95 * (k - (n - 1) / 2)
        c.path([(q - 0.42, y), (q - 0.18, y + 0.3), (q, y + 0.38), (q + 0.2, y + 0.28), (q + 0.42, y)], closed=True,
               fill=colour, width=0.7)


@figure("p1-01-wollaston", size=(FULL, 3.0), kind="apparatus",
        alt="Two glass tubes that are closed above and stand in a bowl of mercury. Under the left one stand the words two "
            "grains, fresh, and under the right one four grains, heated before. The gas fills the same length of both "
            "tubes, and a dashed line joins the two levels.")
def wollaston(c):
    for x, n, words in ((4.2, 2, "2 grains, fresh"), (13.2, 4, "4 grains, heated first")):
        c.path([(x - 2.6, 0.2), (x + 2.6, 0.2), (x + 2.6, LEVEL), (x - 2.6, LEVEL)], closed=True, fill=MERCURY, color=None)
        c.path([(x - 2.6, 2.1), (x - 2.6, 0.2), (x + 2.6, 0.2), (x + 2.6, 2.1)], width=1.6)
        ch.glass.join(c, [ch.glass.tube((x, 0.7), (x, TOP), BORE)], [((x - BORE, 0.7), (x + BORE, 0.7))])
        c.path([(x - BORE + 0.05, 0.6), (x + BORE - 0.05, 0.6), (x + BORE - 0.05, TOP - GAS), (x - BORE + 0.05, TOP - GAS)],
               closed=True, fill=MERCURY, color=None)
        c.segment((x - BORE, TOP - GAS), (x + BORE, TOP - GAS), width=1.0)
        spoon(c, x, -1.15, n, "white" if n == 2 else tint("ink", 0.86))
        c.text((x, -1.75), words)
    c.segment((2.4, TOP - GAS), (15.2, TOP - GAS), color=MARK, dash="dashed", width=1.0)
    c.text((8.7, TOP - GAS + 0.42), "the same mark", color=MARK)
    c.text((4.2 + BORE + 0.3, 6.2), "gas", pos="right")
    c.text((13.2 + BORE + 0.3, 6.2), "gas", pos="right")
    c.text((13.2 + BORE + 0.3, 2.6), "mercury", pos="right")
