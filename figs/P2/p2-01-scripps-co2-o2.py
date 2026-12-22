"""P2, Chapter 1, fig:eqp-scripps-co2-o2. Carbon dioxide and oxygen in the air of Mauna Loa, 1991 to 2025."""

import numpy as np
from _p2_01 import CO2 as BLUE
from _p2_01 import OXYGEN
from _p2_01_air import MONTHS, X_O2, since

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T, GAS, OX = MONTHS["date"], since(MONTHS, "co2_ppm"), since(MONTHS, "o2_per_meg", X_O2)
KEEP = T < 2026
XT = range(1990, 2026, 5)
ALT = ("Two graphs over the years 1991 to 2025, both in ppm of the air and counted from the mean of the year 2000. Above, carbon dioxide "
       "rises in small teeth from about minus 15 to plus 58. Below, oxygen falls in larger teeth from about plus 30 to minus 125. "
       "The same height means the same number of molecules in both graphs, so the lower one is much steeper.")


@figure("p2-01-scripps-co2-o2", size=(FULL, 3.6), aspect="auto", alt=ALT, kind="graph")
def scripps_co2_o2(c):
    f = ph.Frame(c, (1990, 2027), (-20, 70), box=(1990, 0, 2027, 90))
    f.axes("", "", xticks=XT, xticklabels=[""] * len(XT), yticks=(0, 50), over=(0.6, 8))
    g = ph.Frame(c, (1990, 2027), (-135, 30), box=(1990, -185, 2027, -20))
    g.axes("t", "", "years", xticks=XT, yticks=(-100, -50, 0), over=(0.6, 8))
    for h, y, colour in ((f, GAS, BLUE), (g, OX, OXYGEN)):
        ok = KEEP & np.isfinite(y)
        h.curve((T[ok], y[ok]), color=colour, width=0.9)
    c.text(f(1991, 55), "carbon dioxide, in ppm of the air since 2000", pos="right", color=BLUE, gap=0, halo=True)
    c.text(g(1991, -115), "oxygen, in ppm of the air since 2000", pos="right", color=OXYGEN, gap=0, halo=True)
