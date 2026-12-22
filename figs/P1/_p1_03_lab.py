"""The home lab of P1, Chapter 3: the promise of the equation, and one simulated set of readings.

The readings are simulated, because no person has done the lab yet. The program takes the computed gas, leaves in the water
what 50 mL can hold, and adds a random scatter of 0.03 g. It leaves out that near the bend a part of the last hydrogen
ions of the acid stays where it is, so a true glass 3 can lie lower.
"""

import math
import os
import random

import yaml
from _p1_03 import ACIDS, SODA_G, gas, molar

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WATER_L, SCATTER = 0.050, 0.03                         # L of water, and g of scatter, a choice
CUP = 21.3                                             # g for the cup, the plate and the paper, a choice

# The gas that the water holds under 1 bar of CO2 at 25 C, from the Gibbs energies of NBS TN 270.
with open(os.path.join(ROOT, "thermo", "nbs270.yaml"), encoding="utf-8") as f:
    TABLE = yaml.safe_load(f)["species"]
HENRY = math.exp(-(TABLE["CO2(aq)"]["dfG"] - TABLE["CO2(g)"]["dfG"]) * 1000 / (8.314 * 298.15))      # mol/L at 1 bar
KEPT = HENRY * WATER_L * molar("CO2")
assert round(HENRY, 3) == 0.034 and abs(KEPT - 0.074) < 0.001

rnd = random.Random(1)
LOSS = tuple(round(gas(a) - KEPT + rnd.gauss(0, SCATTER), 2) for a in ACIDS)
START = tuple(round(CUP + 1000 * WATER_L + SODA_G + a + rnd.uniform(-0.8, 0.8), 2) for a in ACIDS)
END = tuple(round(a - b, 2) for a, b in zip(START, LOSS, strict=True))

# The numbers that the page of the lab gives.
assert LOSS == (0.31, 0.66, 0.96, 0.95, 0.94)
assert START == (74.04, 74.76, 74.15, 74.55, 76.84) and END == (73.73, 74.10, 73.19, 73.60, 75.90)
assert round(gas(0.5 + 0.5) - gas(0.5), 2) == 0.34 and round(gas(3.0, SODA_G + 0.5) - gas(3.0), 2) == 0.26
assert round(gas(3.0) / molar("CO2") * 0.08314 * 298.15, 1) == 0.6                                  # L in the largest foam
