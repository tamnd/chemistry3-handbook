"""P7, Chapter 5, fig:nst-budget-of-a-millivolt. What five slips cost at 0.01 mol/kg."""

import math

from _p7 import STRUT, page
from _p7_05 import G, ln_gamma, say

from chb.figlib import FULL, MARK, figure

SLIPS = (("no cloud at all", -2 * G * ln_gamma(0.01), "5.2"), ("1 percent in the molality", 2 * G * math.log(1.01), "0.51"),
         ("water vapour forgotten, 3 percent", -G / 2 * math.log(1 - 3.17 / 101.325), "0.41"), ("1 bar in the place of 1 atm", G / 2 * math.log(1.01325), "0.17"),
         ("size 0.40 in the place of 0.50 nm", 2 * G * (ln_gamma(0.01) - ln_gamma(0.01, 25, 0.4)), "0.15"))
assert all(f"{v:.{len(s) - 2}f}" == s for _, v, s in SLIPS), [v for _, v, _ in SLIPS]


@figure("p7-05-budget-of-a-millivolt", size=(FULL, 2.0), kind="graph",
        alt="Five bars. No cloud at all: 5.2 millivolts. One percent in the molality: 0.51. Water vapour forgotten: 0.41. One bar in the place of one atmosphere: 0.17. A size of 0.40 in the "
            "place of 0.50 nanometres: 0.15. A dashed line marks 1 millivolt.")
def budget(c):
    page(c, FULL, 2.0)
    x0, k = 5.9, 1.22
    for j, (words, v, s) in enumerate(SLIPS):
        y = 4.55 - 0.78 * j
        c.path([(x0, y - 0.22), (x0 + k * v, y - 0.22), (x0 + k * v, y + 0.22), (x0, y + 0.22)], closed=True, width=0.8, fill="#D9DEE4", layer=MARK)
        say(c, (x0, y), words, pos="left", gap=4)
        say(c, (x0 + k * max(v, 1), y), s + " mV", gap=5)
    c.segment((x0, 0.95), (x0, 4.95), width=0.9)
    c.segment((x0 + k, 0.95), (x0 + k, 4.95), width=0.8, dash="dashed", color="accent")
    c.text((x0 + k, 0.6), STRUT + "1 mV", color="accent")
