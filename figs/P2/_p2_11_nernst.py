"""The numbers of P2, Section 11.6: a cell while it runs. The curve is simulated by sims/P2/run-down."""

import math
from pathlib import Path

import numpy as np
from _p2_11_table import E0, RT, F

from chb.figlib import physics as pl

RUN = pl.read_table(str(Path(__file__).parents[2] / "sims" / "P2" / "run-down" / "out" / "curve.csv"))
DAYS, VOLTS, CU, ZN = RUN["t_h"] / 24, RUN["voltage_V"], RUN["right_M"], RUN["left_M"]
ESTD = E0["Cu"] - E0["Zn"]
LOGK = 2 * F * ESTD / (RT * math.log(10))
STEP = RT * math.log(10) / F                                                 # V for a factor of ten, z = 1


def volts(log_q, e0=ESTD, z=2):
    """The equation of Nernst at 25 °C, with log Q."""
    return e0 - STEP / z * log_q


def at(day, column):
    """A column of the simulated curve at this day, by a straight line between its points."""
    return float(np.interp(day, DAYS, column))


assert round(LOGK, 2) == 37.24 and round(1000 * STEP, 2) == 59.16 and round(1000 * STEP / 2, 1) == 29.6
# the week and the last night
assert round(at(7, VOLTS), 2) == 1.08 and round(1 - at(7, CU), 2) == 0.62
assert round(at(11, VOLTS), 2) == 1.05 and round(at(11, CU), 2) == 0.03 and round(DAYS[-1], 1) == 11.3
assert round(24 * (DAYS[-1] - 11), 0) == 8
assert round(volts(2), 3) == 1.042 and round(volts(math.log10(1.5 / 0.5)), 3) == 1.087
assert round(volts(math.log10(1.99 / 0.01)), 3) == 1.033
# the last copper ion in 50 mL
ONE = 1 / (6.02214076e23 * 0.050)
assert f"{ONE:.1e}" == "3.3e-23" and round(volts(math.log10(2 / ONE)), 2) == 0.43 and round(math.log10(2 / ONE)) == 23
assert f"{6.02214076e23 * 0.050:.1e}" == "3.0e+22"
# one metal twice, 0.010 and 1.0 mol/L
assert round(1000 * -volts(2, 0)) == 59
# acid: hydrogen at 1 bar, z = 1 for each H+
assert round(1000 * STEP * 310.15 / 298.15, 1) == 61.5
# the coins: pH 3 and 1e-4 mol/L of zinc ions
H3, ZN4, O3 = -STEP * 3, volts(4, E0["Zn"]), E0["O2"] - STEP * 3
assert (round(H3, 3), round(ZN4, 3), round(H3 - ZN4, 2), round(O3, 2)) == (-0.177, -0.880, 0.70, 1.05)
assert round(O3 - ZN4, 2) == 1.93
