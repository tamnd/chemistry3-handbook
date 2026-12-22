"""P2, Chapter 3, fig:hea-lab-two-reactions. Simulated readings of the two cups of the home lab, each 10 s for 6 minutes.

The rule: the reaction runs with a rate constant, and the cup takes heat from the room or gives heat to it in proportion to
the difference of temperature. The curve is the exact solution of the balance of energy (exr:hea-slow-reaction), and each
reading has a scatter of 0.1 K from a fixed seed. The rate constants, the leak and the 15 J/K of the cup are our choice.
"""

import math
import random

from _p2_03 import HEAT_IN, HEAT_OUT, dh, molar

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

ROOM, LEAK, CUP, WATER = 22.0, 0.25, 15.0, 4.18        # °C, J/(K s), J/K, J/(g K)
# the cold cup: 8.00 g of soda in an acid solution with 100 g of water
N_SODA, N_ACID = 8.00 / 84.006, 10.0 / 192.12
GIVEN = N_SODA / N_ACID                                # hydrogen ions that each citric acid has to give
ION = (4.07 + (GIVEN - 1) * 2.23) / GIVEN              # kJ/mol of H+, Goldberg, Kishore and Lennen 2002, table 7.22
DISSOLVE = dh({"CO2(g)": 1}, {"CO2(aq)": 1})
STAYS = 0.15 / 44.009 / N_SODA                         # the part of the gas that stays in the water, chapter 1
BARE = dh({"NaHCO3(cr)": 1, "H+(aq)": 1}, {"Na+(aq)": 1, "CO2(g)": 1, "H2O(l)": 1})
DH_COLD = BARE + ION + STAYS * DISSOLVE
C_COLD = 100 * WATER + CUP
# the warm cup: 100 g of peroxide with 3.00 percent and 10 g of water with yeast
N_PEROXIDE = 3.00 / 34.01
DH_WARM = dh({"H2O2(aq)": 1}, {"H2O(l)": 1, "O2(g)": 0.5})
C_WARM = 110 * WATER + CUP
assert (round(N_SODA, 4), round(N_ACID, 4), round(GIVEN, 2)) == (0.0952, 0.0521, 1.83)
assert (round(BARE, 2), round(ION, 2), round(STAYS, 3), round(DISSOLVE, 2)) == (31.35, 3.24, 0.036, -20.29)
assert (round(DH_COLD, 1), round(DH_WARM, 2), round(C_COLD), round(C_WARM)) == (33.9, -94.66, 433, 475)


def cup(n, enthalpy, capacity, k, seed):
    """The full change of the temperature and the 37 readings (s, °C)."""
    full, lam = -1000 * n * enthalpy / capacity, LEAK / capacity
    rng = random.Random(seed)
    read = [(t, round(ROOM + full * k / (k - lam) * (math.exp(-lam * t) - math.exp(-k * t)) + rng.gauss(0, 0.1), 1))
            for t in range(0, 361, 10)]
    return full, [(0, ROOM), *read[1:]]                # the start is read before the mixing


def result(n, capacity, read):
    """The line through the readings from 180 s on: the reading at zero, its standard error and the enthalpy (kJ/mol)."""
    late = [(t, y) for t, y in read if t >= 180]
    line = pl.linear_fit(*zip(*late, strict=True))
    return line, -capacity * (line.intercept - ROOM) / n / 1000


FULL_COLD, COLD = cup(N_SODA, DH_COLD, C_COLD, 0.06, 5)
FULL_WARM, WARM = cup(N_PEROXIDE, DH_WARM, C_WARM, 0.03, 8)
LINE_COLD, H_COLD = result(N_SODA, C_COLD, COLD)
LINE_WARM, H_WARM = result(N_PEROXIDE, C_WARM, WARM)
# what the page prints
assert [COLD[i][1] for i in range(0, 37, 3)] == [22.0, 15.6, 15.1, 14.8, 14.9, 15.1, 15.2, 15.3, 15.4, 15.6, 15.9, 16.0, 16.0]
assert [WARM[i][1] for i in range(0, 37, 3)] == [22.0, 32.5, 36.5, 37.8, 38.4, 38.4, 38.0, 38.0, 37.9, 37.6, 37.1, 37.0, 36.9]
assert (round(FULL_COLD, 1), round(FULL_WARM, 1)) == (-7.4, 17.6)
assert (round(float(LINE_COLD.intercept), 1), round(float(LINE_WARM.intercept), 1)) == (14.6, 39.6)
assert (round(LINE_COLD.intercept_err, 1), round(LINE_WARM.intercept_err, 1)) == (0.1, 0.1)
assert (round(H_COLD), round(H_WARM)) == (34, -95)


@figure("p2-03-lab-two-reactions", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Simulated readings of two cups from 0 to 360 seconds. The cup with peroxide and yeast climbs from 22 to 38 "
            "degrees in two minutes and then cools slowly. The cup with soda and acid falls to 15 degrees in one minute "
            "and then warms slowly. A straight line through the late readings of each cup goes back to the time zero, "
            "where it meets 39.6 and 14.6 degrees.")
def lab_two_reactions(c):
    pl.plot_frame(c, 0, 370, 10, 42, x="t", y=r"\mathrm{temperature}", xunit="s", yunit=r"^\circ C",
                  xticks=range(0, 361, 60), yticks=range(10, 41, 5))
    c.segment((0, ROOM), (370, ROOM), color="muted", width=0.7, dash="dashed")
    c.text((365, ROOM), "the room", pos="above left", color="muted")
    for read, line, colour in ((WARM, LINE_WARM, HEAT_OUT), (COLD, LINE_COLD, HEAT_IN)):
        c.segment((0, line(0)), (180, line(180)), color=colour, width=1.0, dash="dashed")
        c.segment((180, line(180)), (360, line(360)), color=colour, width=1.0)
        for t, y in read:
            c.point((t, y), color=colour, r=1.8)
        c.point((0, float(line(0))), color=colour, r=3.0, hollow=True)
    c.text((8, 41.4), "39.6 °C", pos="right", color=HEAT_OUT)
    c.text((8, 12.9), "14.6 °C", pos="right", color=HEAT_IN)
    c.text((200, 33.5), "peroxide and yeast", pos="right", color=HEAT_OUT)
    c.text((200, 18.6), "soda and citric acid", pos="right", color=HEAT_IN)
