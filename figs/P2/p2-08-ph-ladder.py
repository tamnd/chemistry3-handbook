"""P2, Chapter 8, fig:pro-ph-ladder. The pH of things from the home, each with its range and its source."""

import math

from _p2_08 import ACID, BASE, KW, ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

KB = 10 ** -(14 - 10.33)                               # the carbonate ion, from the pKa of hydrogencarbonate
X = (-KB + math.sqrt(KB * KB + 4 * KB * 0.10)) / 2     # the hydroxide in 0.10 mol/L of washing soda
SODA, LIME, BAKING = ph(KW / X), ph(KW / 0.040), (6.37 + 10.33) / 2
assert (round(SODA, 1), round(LIME, 1), round(BAKING, 2)) == (11.7, 12.6, 8.35)

# name, lowest, highest pH, source: f fda2007, r reddy2016, t tarun2014, d dressman1990, n noaa2026, c computed here
THINGS = (("stomach before a meal", 1.7, 1.7, "d"), ("lemon juice", 2.0, 2.6, "f"), ("cola", 2.34, 2.40, "r"),
          ("vinegar", 2.4, 3.4, "f"), ("orange juice", 3.30, 4.19, "f"), ("tomatoes", 4.3, 4.9, "f"),
          ("sparkling water", 4.96, 5.25, "r"), ("black coffee", 5.11, 5.11, "r"), ("white bread", 5.0, 6.2, "f"),
          ("clean rain", 5.6, 5.6, "c"), ("milk", 6.4, 6.8, "f"), ("shampoo, most kinds", 6, 7, "t"),
          ("pure water", 7.0, 7.0, "c"), ("tap water, one city", 7.15, 7.25, "r"), ("egg white", 7.96, 7.96, "f"),
          ("sea water", 8.1, 8.1, "n"), ("baking soda in water", BAKING, BAKING, "c"), ("bath soap, most kinds", 9, 10, "t"),
          ("washing soda in water", SODA, SODA, "c"), ("lime water", LIME, LIME, "c"))
assert len(THINGS) == 20


@figure("p2-08-ph-ladder", size=(FULL, 3.6), kind="graph", aspect="auto",
        alt="Twenty things from the home on a scale of pH from 0 to 14, from the stomach at 1.7 and lemon juice from 2.0 "
            "to 2.6 at the top, over vinegar, coffee, milk at 6.4 to 6.8, sea water at 8.1 and soap from 9 to 10, to "
            "washing soda at 11.7 and lime water at 12.6. Measured ranges are bars or full dots, computed values are "
            "open circles.")
def ph_ladder(c):
    n = len(THINGS)
    pl.plot_frame(c, 0, 14, 0, n, x="\\mathrm{pH}", xticks=range(0, 15), yticks=(), y="")
    c.segment((7, 0), (7, n), color="ink", width=0.8, dash="dashed")
    for k, (name, lo, hi, src) in enumerate(THINGS):
        y = n - k - 0.5
        colour = "ink" if name == "pure water" else ACID if hi < 7.01 else BASE
        if hi - lo > 0.08:
            c.segment((lo, y), (hi, y), color=colour, width=3.6)
        elif src == "c":
            c.point((lo, y), color=colour, r=2.4, hollow=True)
        else:
            c.point(((lo + hi) / 2, y), color=colour, r=2.4)
        c.text((0, y), name, pos="left", tick=True, gap=6)
