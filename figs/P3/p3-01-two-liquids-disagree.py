"""P3, Chapter 1, fig:zer-two-liquids-disagree. What thermometers with toluene and with water would show, from data/P3/gas-thermometer."""

import numpy as np
from _p3 import STRUT
from _p3_01 import rows

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

TABLE = rows("data/P3/gas-thermometer/extract/liquids.csv")


def shows(name):
    t, v = np.array([(r["t_C"], r["volume_cm3_g"]) for r in TABLE if r["liquid"] == name]).T
    return t, 100 * (v - v[0]) / (v[-1] - v[0])


TOL, WATER = shows("toluene"), shows("water")
assert round(TOL[1][5]) == 46 and round(WATER[1][5]) == 28


@figure("p3-01-two-liquids-disagree", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="The number on the thermometer against the temperature of the bath, from 0 to 100 degrees Celsius. All curves meet at 0 and at 100. The dashed line is the bath. The curve of toluene "
            "hangs a little below it, with 46 at 50 degrees. The curve of water hangs far below, with 28 at 50 degrees.")
def disagree(c):
    ph.plot_frame(c, 0, 100, 0, 100, x=r"\text{bath}", xunit="°C", y=r"\text{number on the thermometer}", xticks=range(0, 101, 20), yticks=range(0, 101, 20))
    c.path([(0, 0), (100, 100)], color="muted", width=0.8, dash="dashed")
    for (t, s), colour, dash in ((TOL, "series1", "solid"), (WATER, "series2", "solid")):
        fine = np.linspace(t[0], t[-1], 161)
        c.path(list(zip(fine, np.polyval(np.polyfit(t, s, 6), fine), strict=True)), color=colour, width=1.3, dash=dash)
        c.points(list(zip(t, s, strict=True)), color=colour, r=1.5)
    c.helper((50, 0), (50, 50))
    c.path([(33, 70), (49.4, 47.5)], color="muted", width=0.6)
    c.text((36, 74), STRUT + "toluene shows 46", pos="left", color="series1", gap=1)
    c.text((52, 23), STRUT + "water shows 28", pos="right", color="series2", gap=1)
    c.text((40, 47), STRUT + "the bath", pos="left", color="mutedtext", gap=1)
