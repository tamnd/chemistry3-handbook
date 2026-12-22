"""Shared by the figures of P1, Section 11.4: the numbers of the dipole moments, in debye, and small drawings of arrows.

The measured moments are those of Nelson, Lide and Maryott, NSRDS-NBS 10 (1967).
"""

import math

import numpy as np

from chb.figlib import domains, molecules

DEBYE = 1e-20 / 2997924580                                  # C m: 1 D is 1e-18 esu cm, and 1 C is 2997924580 esu
CHARGE = 1.602176634e-19                                    # C
MU = {"HCl": 1.08, "H2O": 1.85, "NH3": 1.47, "NF3": 0.235, "PH3": 0.58, "PF3": 1.03,
      "CH3Cl": 1.87, "CH2Cl2": 1.60, "CHCl3": 1.01, "CO2": 0.0, "CCl4": 0.0}
HCL = 127.455                                               # pm, structures/hydrogen-chloride.yaml
OH = 95.8                                                   # pm, structures/water.yaml
WATER = molecules.structure("structures/water.yaml")
BENT = domains.angle(WATER, 2, 1, 3)


def full(length):
    """The moment of a whole elementary charge moved by this length in picometres, in debye."""
    return CHARGE * length * 1e-12 / DEBYE


def two(size, angle):
    """The sum of two arrows of one size with this angle between them, in degrees."""
    return 2 * size * math.cos(math.radians(angle / 2))


BOND = MU["H2O"] / two(1, BENT)                             # the arrow of one O-H bond in water

# The numbers of the text.
assert round(DEBYE / 1e-30, 5) == 3.33564
assert round(full(HCL), 2) == 6.12 and round(MU["HCl"] / full(HCL), 2) == 0.18
assert round(BENT, 1) == 104.5 and round(BOND, 2) == 1.51
assert round(full(OH), 2) == 4.60 and round(BOND / full(OH), 2) == 0.33
assert round(two(1.51, 104.5), 2) == 1.85 and abs(two(1.51, 180)) < 1e-12
_v = domains.dipole(WATER, {(1, 2): BOND, (1, 3): BOND})     # the second way: the vectors of the measured places
assert abs(np.linalg.norm(_v) - 1.85) < 1e-9


def three(size, angle):
    """The sum of three arrows of one size from the top of a pyramid, with this angle between two of them."""
    s = 2 / math.sqrt(3) * math.sin(math.radians(angle / 2))  # the sine of the angle between a bond and the axis
    return 3 * size * math.sqrt(1 - s * s)


assert round(MU["NH3"] / three(1, 106.67), 2) == 1.30 and round(MU["NF3"] / three(1, 102.37), 2) == 0.18
