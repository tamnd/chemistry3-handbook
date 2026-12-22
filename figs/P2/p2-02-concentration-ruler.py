"""P2, Chapter 2, fig:sol-concentration-ruler. The concentrations of the chapter on one log ruler."""

import math

from _p2_02 import DYE, M_DYE, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WATER = 997.0 / 18.015                          # mol of water in a litre of water
SEA = 10.781 / 22.990 * 1.025                   # sodium: g in 1 kg (ioc2010), about 1.025 kg in a litre
DYE_1 = 1e-3 / M_DYE / 0.200
ROWS = ((WATER, "water in water", MARK), (0.88, "3 percent peroxide", MARK), (SEA, "sodium in the sea", MARK),
        (1000e-3 / 176.12 / 0.100, "vitamin C, a tablet in 100 mL", MARK),
        (24e-3 / 35.45, "chloride in the Mississippi", MARK), (DYE_1, "dye, first glass", DYE), (DYE_1 / 1e7, "dye, eighth glass", DYE))
assert [f"{v:.2g}" for v, *_ in ROWS] == ["55", "0.88", "0.48", "0.057", "0.00068", "6.3e-06", "6.3e-13"]
TOP = 3


@figure("p2-02-concentration-ruler", size=(FULL, 2.35), kind="graph",
        alt="A log axis of concentration from 10 to the minus 13 to 100 moles in a litre, with seven points: water in water "
            "55, 3 percent peroxide 0.88, sodium in the sea 0.48, a tablet of vitamin C in 100 mL 0.057, chloride in the "
            "Mississippi 0.00068, dye in the first glass 0.0000063, and dye in the eighth glass ten million times less.")
def concentration_ruler(c):
    f = pl.Frame(c, (-13, 2.3), (0, 7), box=(0, 0, 23.2, 5.2))
    ticks = [-12, -9, -6, -3, 0]
    f.axes("\\text{concentration}", "", xunit="mol/L", xticks=ticks, yticks=[], xticklabels=[f"10^{{{t}}}" if t else "1" for t in ticks],
           grid=False)
    for k, (v, words, colour) in enumerate(ROWS):
        p = f(math.log10(v), 6.5 - k)
        c.segment((p[0], f(0, 0)[1]), p, color="muted", width=0.35)
        c.circle(p, 0.17, color=None, fill=colour)
        c.text(p + ((-0.35, 0) if k < 6 else (0.35, 0)), words, pos="left" if k < 6 else "right", gap=0)
