"""The four molecules of @exr:une-four-molecules, in the problem and in the solution: the shapes, turned alike in both drawings."""

import math

from _s14_05 import DIPOLE
from _s14_06 import bent
from chb.figlib import domains

# Carbon disulfide has no line in the table of refs/nelson1967: it is straight, like CO2, so its dipole moment is zero.
# name, middle, ends, order of the bonds, turn, tilt, places, dipole moment in debye
TETRA = domains.directions(4)[0]
FOUR = [("CF_4", "C", ["F"] * 4, None, 24, 12, TETRA, DIPOLE["CF4"]), ("CHF_3", "C", ["H", "F", "F", "F"], None, 24, 12, TETRA, DIPOLE["CHF3"]),
        ("CS_2", "C", ["S"] * 2, [2, 2], 0, 0, domains.directions(2)[0], 0.0),
        ("OF_2", "O", ["F"] * 2, None, 0, 0, bent(103.1, 2), DIPOLE["OF2"])]
assert [round(m[-1], 2) for m in FOUR] == [0, 1.65, 0, 0.3] and math.isclose(TETRA[0][1], 1, abs_tol=0.01)
