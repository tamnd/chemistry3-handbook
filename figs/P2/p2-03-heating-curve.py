"""P2, Chapter 3, fig:hea-heating-curve. 100 g of ice at -20 °C on a plate that gives 500 W, computed from table values."""

from _p2_03 import C_WATER, M_WATER, SYSTEM, cp, hf

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

GRAMS, WATTS = 100.0, 500.0
C_ICE = 2.097                                          # J/(g K) at 0 °C (iapws2009, table 6), taken as constant
MELT = 333.4                                           # J/g at 0 °C (feistel2006, table 19)
C_STEAM = cp("H2O(g)") / M_WATER
BOIL = 1000 * (hf("H2O(g)") - hf("H2O(l)")) / M_WATER + (C_STEAM - C_WATER) * 75        # J/g at 100 °C
STEPS = [(-20, 0, C_ICE * 20), (0, 0, MELT), (0, 100, C_WATER * 100), (100, 100, BOIL), (100, 120, C_STEAM * 20)]
assert round(BOIL, -1) == 2270


def corners():
    t, out = 0.0, [(0.0, -20.0)]
    for _, end, joules in STEPS:
        t += joules * GRAMS / WATTS / 60
        out.append((t, end))
    return out


PTS = corners()                                        # min, °C
assert round(PTS[2][0] - PTS[1][0], 1) == 1.1 and round(PTS[4][0] - PTS[3][0], 1) == 7.6


@figure("p2-03-heating-curve", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Temperature against time for 100 grams of ice that gets 500 watts. The line climbs from minus 20 to 0 "
            "degrees, stays level for 1.1 minutes while the ice melts, climbs to 100 degrees, stays level for 7.6 "
            "minutes while the water boils, and climbs again.")
def heating_curve(c):
    ph.plot_frame(c, 0, 11, -20, 120, x="t", y=r"\mathrm{temperature}", xunit="min", yunit=r"^\circ C", xticks=range(0, 11, 5),
                  yticks=range(-20, 121, 20))
    c.curve(PTS, color=SYSTEM, width=1.4)
    c.text((PTS[1][0], 0), "ice melts", pos="below right")
    c.text((PTS[2][0] + 0.8, 50), "water warms", pos="right")
    c.text(((PTS[3][0] + PTS[4][0]) / 2, 100), "water boils", pos="below")
