"""P2, Chapter 10, fig:sto-against-ph. Three solids in water that something holds at a fixed pH."""

import math

from _p2_10 import K1, K2, KSP, LOGK, MARK, OH, solubility

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def share(ph):
    h = 10 ** -ph
    return 1 / (1 + h / K2 + h * h / (K1 * K2))


def calcite(ph):
    return math.sqrt(KSP / share(ph))


def brucite(ph):
    return 10 ** (LOGK["Mg(OH)2"] + 2 * (14 - ph))


for q, mg in ((12, 5.8), (11, 6.3), (10, 10), (9, 27), (8, 85), (7, 290), (6, 1500)):
    assert abs(calcite(q) * 100090 / mg - 1) < 0.03, q
assert round(brucite(9), 3) == 0.069 and round(1 / share(7), -2) == 2600


@figure("p2-10-solubility-against-ph", size=(FULL, 2.9), kind="graph",
        alt="A log axis of the dissolved solid against the pH from 6 to 12. Magnesium hydroxide falls in a straight steep "
            "line, from 1 mole in a litre at pH 8.4 to less than a millionth at pH 12. Calcite falls from 0.015 at pH 6 and "
            "bends to a flat end near 6 hundred-thousandths. Silver chloride is a flat line near 1 hundred-thousandth.")
def against(c):
    f = pl.Frame(c, (6, 12), (-7, 0), box=(0, 0, 18, 7.6))
    f.axes("\\text{pH}", "\\text{dissolved}", yunit="\\text{mol/L}", xticks=list(range(6, 13)), yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    top = 14 + LOGK["Mg(OH)2"] / 2
    c.path([f(top, 0), f(11.9, math.log10(brucite(11.9)))], color=OH, width=1.8)
    c.path([f(6 + k / 20, math.log10(calcite(6 + k / 20))) for k in range(121)], color=MARK, width=2.0)
    p = math.log10(solubility("AgCl"))
    c.segment(f(6, p), f(12, p), color="ink", width=1.4)
    c.text(f(9.15, -1.1), "magnesium hydroxide", pos="right", gap=0, color=OH)
    c.text(f(6.3, -2.75), "calcite", pos="right", gap=0, color=MARK)
    c.text(f(6.3, p + 0.4), "silver chloride", pos="right", gap=0)
