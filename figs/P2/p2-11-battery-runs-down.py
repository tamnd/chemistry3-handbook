"""P2, Chapter 11, fig:ele-battery-runs-down. The simulated voltage of the cell of zinc and copper on its lamp."""

import math

from _p2_11 import BLUE, COPPER, glass, liquid, plate
from _p2_11_nernst import CU, DAYS, VOLTS, at

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

COLOURS = "real"         # metals, solutions and an indicator: no other colours in dark mode

SHOWN = ((0, 0), (4, 4), (8, 8), (11, 10.55), (12, 12.25))                      # day, place of its beaker


@figure("p2-11-battery-runs-down", size=(FULL, 3.4), kind="graph",
        alt="Top: the copper beaker on day 0, 4, 8, 11 and 12. The solution goes from deep blue to nearly colourless, and "
            "the copper strip gets thicker. Below: the simulated voltage against time in days. It starts at 1.10 volts, "
            "is 1.05 volts on day 11, and falls straight down to zero after 11.3 days.")
def runs_down(c):
    f = pl.Frame(c, (0, 12), (0, 1.2), box=(0, 0, 13.2, 3.9))
    f.axes(r"\mathrm{time}", "E", "d", "V", xticks=range(0, 13, 2), yticks=(0, 0.4, 0.8, 1.2),
           yticklabels=("0", "0.4", "0.8", "1.2"))
    c.path(list(f.pts(DAYS, VOLTS)) + [f(12, 0)], width=1.8)
    c.text(f(5.5, 0.93), "simulated: 50 mL each, 1 mol/L, 110 ohm")
    c.text(f(11.15, 0.45), "flat after 11.3 days", pos="left", gap=0)
    for d, place in SHOWN:
        m = at(d, CU) if d < DAYS[-1] else 0
        x = f(place, 0)[0]
        w, y = 0.62, 4.75
        k = 1 - 0.75 * math.sqrt(m)                                          # the tint: 1 is white
        liquid(c, x - w, y, x + w, y + 1.05, BLUE, k)
        glass(c, x - w, y, x + w, y + 1.35, lip=0.08)
        half = 0.09 + 0.09 * (1 - m)
        plate(c, x - half, y + 0.15, x + half, y + 1.65, COPPER, width=0.5)
        c.segment((x, y - 0.12), f(d, at(d, VOLTS) + 0.03) if d < 12 else f(12, 0.03), color="muted", width=0.4)
