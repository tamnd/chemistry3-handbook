"""P2, Chapter 9, fig:buf-blood-closed-open. The same acid in a closed vessel and in one that keeps its CO2."""

import math

from _p2_09 import KPA, PK_BLOOD, S_KPA, blood

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

HCO3, CO2 = 24.0, S_KPA * 40 * KPA                     # mmol/L


def closed(x):
    """The pH after x mmol/L of strong acid when no CO2 can leave."""
    return PK_BLOOD + math.log10((HCO3 - x) / (CO2 + x))


def opened(x):
    """The same when the CO2 stays at its old value."""
    return blood(HCO3 - x, 40 * KPA)


assert round(CO2, 2) == 1.23 and [round(f(10), 2) for f in (closed, opened)] == [6.20, 7.16]
SLOPE = 0.001 / (opened(0) - opened(0.001)), 0.001 / (closed(0) - closed(0.001))
assert round(SLOPE[0]) == 55 and round(SLOPE[1], 1) == 2.7 and round(SLOPE[0] / SLOPE[1], 1) == round((HCO3 + CO2) / CO2, 1)


@figure("p2-09-blood-closed-open", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="The pH against the strong acid that is added to a solution like blood, from 0 to 20 mmol in a litre. Both curves "
            "start at 7.40. With a closed lid the pH falls to 6.20 at 10 mmol/L and to 5.4 at 20. When the carbon dioxide "
            "can leave, it falls to 7.16 at 10 mmol/L and to 6.6 at 20.")
def blood_closed_open(c):
    pl.plot_frame(c, 0, 20, 5, 8, x="\\mathrm{strong\\ acid\\ added}", y="\\mathrm{pH}", xunit="mmol/L",
                  xticks=(0, 5, 10, 15, 20), yticks=(5, 5.5, 6, 6.5, 7, 7.5, 8), yticklabels=("5", "", "6", "", "7", "", "8"))
    grid = [k / 20 for k in range(401)]
    c.curve([(x, opened(x)) for x in grid], color="accent", width=1.8)
    c.curve([(x, closed(x)) for x in grid], color="ink", width=1.4, dash="dashed")
    for f in (opened, closed):
        c.point((10, f(10)), color="ink", r=2.8)
        c.label((10, f(10)), f"{f(10):.2f}", pos="above right", tick=True, gap=4)
    c.text((4.5, opened(4.5)), "the CO$_2$ leaves", pos="above right", gap=5, tick=True)
    c.text((5.0, closed(5.0)), "closed", pos="below left", gap=7, tick=True)
