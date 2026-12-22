"""Shared by the figures of F1, Chapter 9, Sections 9.5 and 9.6: two levels with a coupling, and chains of equal levels.

Each number that the text gives is checked here, or in the program of its figure, with an `assert`.
"""

import math

import numpy as np


# ------------------------------------------------------------------- two levels
def levels(e1, e2, beta):
    """The two new levels, the lower one first, and the share of orbital 1 in the lower one."""
    m, d = (e1 + e2) / 2, (e2 - e1) / 2
    r = math.hypot(d, beta)
    return m - r, m + r, (1 + d / r) / 2


LOW, HIGH, SHARE = levels(0, 3, -1)
assert np.allclose(np.linalg.eigvalsh([[0, -1], [-1, 3]]), (LOW, HIGH)) and (round(LOW, 3), round(HIGH, 3)) == (-0.303, 3.303)
assert round(SHARE, 3) == 0.916 and round(LOW**2, 4) == 0.0917 and round(math.sqrt(3.25), 3) == 1.803 and round(LOW * HIGH, 9) == -1
w, v = np.linalg.eigh([[0, -1], [-1, 3]])
assert np.allclose(v[:, 0] ** 2, (SHARE, 1 - SHARE)) and np.allclose(v[1, 0] / v[0, 0], -LOW)

# ------------------------------------------------------------------- the pair of levels of CO2 (nistco2vib2026), 1/cm
LINES, STRETCH, BEND = (1285.40, 1388.15), 1333, 667
OTHER_LEVEL = sum(LINES) - STRETCH                     # the double step of the bend without the coupling
HALF_NEW, HALF_OLD = (LINES[1] - LINES[0]) / 2, (OTHER_LEVEL - STRETCH) / 2
COUPLING = math.sqrt(HALF_NEW**2 - HALF_OLD**2)
assert (round(OTHER_LEVEL, 2), round(HALF_NEW, 1), round(HALF_OLD, 1), round(COUPLING, 1)) == (1340.55, 51.4, 3.8, 51.2)
assert round((1 + HALF_OLD / HALF_NEW) / 2, 2) == 0.54 and np.allclose(levels(STRETCH, OTHER_LEVEL, COUPLING)[:2], LINES)
