"""E1, Chapter 9, fig:scl-ladder. The pH of things of the house, from lemon to a strong base."""

import math

from _e1_09 import BAD, GOOD, quad

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl

KB = 10 ** -(14 - 10.33)                               # the carbonate ion, from the pKa of hydrogencarbonate
X = (-KB + math.sqrt(KB * KB + 4 * KB * 0.10)) / 2     # the hydroxide in 0.10 mol/L of washing soda
WASHING, BAKING, STRONG = 14 + math.log10(X), (6.37 + 10.33) / 2, 14 + math.log10(1.0)
assert (round(WASHING, 1), round(BAKING, 2), STRONG) == (11.7, 8.35, 14)
LOW, HIGH = 2, 11.5                                    # clp2008, Annex I, 3.2.2.2.5

# name, lowest, highest pH, and m for measured or c for computed. fda2007: lemon, vinegar; reddy2016: tap; tarun2014: soap
THINGS = (("lemon juice", 2.0, 2.6, "m"), ("vinegar", 2.4, 3.4, "m"), ("clean rain", 5.6, 5.6, "c"), ("tap water, one city", 7.15, 7.25, "m"),
          ("baking soda in water", BAKING, BAKING, "c"), ("bath soap, most kinds", 9, 10, "m"),
          ("washing soda in water", WASHING, WASHING, "c"), ("caustic soda, 1 mol in a litre", STRONG, STRONG, "c"))


@figure("e1-09-ladder-of-the-house", size=(FULL, 2.5), kind="graph", aspect="auto",
        alt="A scale of pH from 0 to 14 with eight things: lemon juice from 2.0 to 2.6, vinegar from 2.4 to 3.4, rain at 5.6, tap water at "
            "7.2, baking soda at 8.4, soap from 9 to 10, washing soda at 11.7 and caustic soda at 14. The fields up to pH 2 and from pH "
            "11.5 are marked: there a law takes a product as one that burns the skin.")
def ladder(c):
    n = len(THINGS)
    pl.plot_frame(c, 0, 14, 0, n, x="\\mathrm{pH}", xticks=range(0, 15), yticks=(), y="")
    for a, b in ((0, LOW), (HIGH, 14.35)):
        quad(c, a, 0, b, n, color=None, fill=tint(BAD, 0.86), layer=BACK)
    for k, (name, lo, hi, kind) in enumerate(THINGS):
        y = n - k - 0.5
        colour = BAD if hi < 7 else GOOD
        if hi - lo > 0.15:
            c.segment((lo, y), (hi, y), color=colour, width=4)
        else:
            c.point(((lo + hi) / 2, y), color=colour, r=2.6, hollow=kind == "c")
        c.text((0, y), name, pos="left", tick=True, gap=6)
