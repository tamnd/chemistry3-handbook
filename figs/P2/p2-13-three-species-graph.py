"""P2, Chapter 13, fig:sea-three-species-graph. The three forms of the carbon in sea water against the pH."""

import math

from _p2_13 import BICARB, CARB, GAS, LAST, MARK, constants, shares, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

K = constants(*LAST[:2])
PK = (-math.log10(K[1]), -math.log10(K[2]))
assert [round(v, 2) for v in PK] == [5.84, 8.95]
assert [round(100 * v, 1) for v in shares(8.038, K)] == [0.6, 88.7, 10.8]
FRESH = (6.37, 10.33)


def fresh(p):
    h, a, b = 10 ** -p, 10 ** -FRESH[0], 10 ** -FRESH[1]
    d = h * h + a * h + a * b
    return h * h / d, a * h / d, a * b / d


@figure("p2-13-three-species-graph", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="The shares of the carbon against the pH from 4 to 12. In sea water carbon dioxide falls through one half at pH "
            "5.84 and carbonate rises through one half at 8.95. A narrow band marks pH 8.04 to 8.11: 88 percent "
            "hydrogencarbonate, 11 percent carbonate, less than 1 percent carbon dioxide. Thin dashed curves for "
            "pure water lie farther right, with 6.37 and 10.33.")
def three_species_graph(c):
    f = pl.Frame(c, (4, 12), (0, 112))
    a, b = f(8.037, 0), f(8.110, 100)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(MARK, 0.55), layer=BACK)
    f.axes("\\mathrm{pH}", "\\text{share of the carbon}", yunit="\\%", xticks=range(4, 13), yticks=(0, 25, 50, 75, 100))
    for j, col in enumerate((GAS, BICARB, CARB)):
        f.curve(lambda p, j=j: 100 * fresh(p)[j], 4, 12, color=col, width=0.7, dash="dashed")
        f.curve(lambda p, j=j: 100 * shares(p, K)[j], 4, 12, color=col, width=1.7)
    for p, y, words, col in ((4.6, 88, "CO_2", GAS), (7.3, 88, "HCO_3^-", BICARB), (10.9, 88, "CO_3^{2-}", CARB)):
        c.label(f(p, y), f"\\mathrm{{{words}}}", color=col, gap=0, pos="center", halo=True)
    c.text(f(8.07, 107), "the sea of today", pos="center", color=MARK, halo=True, tick=True)
