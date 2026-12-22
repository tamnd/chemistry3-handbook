"""The home lab of P2, Chapter 1: what the equation promises, and one simulated set of readings.

The readings are simulated. No person has done the lab yet. The program takes the loss that the equation gives, keeps 0.15 g
of the gas in the water, and adds a random scatter of 0.04 g. `KEEPS` checks the 0.15 g with NBS Technical Note 270.
"""

import math
import os
import random

import numpy as np
import yaml
from _p2_01 import KEPT, molar

from chb.figlib import physics as ph

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ACID_G = 5.00                                          # g of citric acid in each cup
SCATTER = 0.04                                         # g, a choice
RISE = molar("CO2") / molar("NaHCO3")                  # g of gas for 1 g of soda, while soda is the short one


def level(k=3):
    """The largest loss in g when one unit of acid takes k units of soda."""
    return k * ACID_G / molar("C6H8O7") * molar("CO2")


def bend(k=3):
    return k * ACID_G / molar("C6H8O7") * molar("NaHCO3")


def promise(m, k=3):
    return min(RISE * m, level(k))


assert (round(RISE, 3), round(bend(), 2), round(level(), 2)) == (0.524, 6.56, 3.44)
assert [round(level(k), 2) for k in (2, 4)] == [2.29, 4.58]

# The gas that 100 mL of water hold under 1 bar of CO2 at 25 C, from the Gibbs energies of NBS TN 270.
with open(os.path.join(ROOT, "thermo", "nbs270.yaml"), encoding="utf-8") as f:
    TABLE = yaml.safe_load(f)["species"]
HENRY = math.exp(-(TABLE["CO2(aq)"]["dfG"] - TABLE["CO2(g)"]["dfG"]) * 1000 / (8.314 * 298.15))      # mol/L at 1 bar
KEEPS = HENRY * 0.100 * molar("CO2")
assert round(HENRY, 3) == 0.034 and round(KEEPS, 2) == KEPT == 0.15

# The gas that stands in the cup: 0.4 L of CO2 in place of air, both at 25 C and 1 bar.
LITRE = 0.08314 * 298.15                               # L of a gas for one mole
INVISIBLE = 0.4 / LITRE * (molar("CO2") - 28.97)
assert round(INVISIBLE, 2) == 0.24

SODA = (2.03, 3.98, 6.05, 8.01, 9.97, 6.02)            # g, the masses that the reader puts on the paper, in the order of the lab
rnd = random.Random(1)
LOSS = tuple(round(promise(m) - KEPT + rnd.gauss(0, SCATTER), 2) for m in SODA)
START = tuple(round(17.3 + 100 + ACID_G + m + rnd.uniform(-0.8, 0.8), 2) for m in SODA)              # cup, plate and paper have 17.3 g
END = tuple(round(a - b, 2) for a, b in zip(START, LOSS, strict=True))
GAP = tuple(b - promise(m) for m, b in zip(SODA, LOSS, strict=True))
UP = [k for k, m in enumerate(SODA) if m < bend()]
FIT = ph.linear_fit([SODA[k] for k in UP], [LOSS[k] for k in UP])
FLAT = float(np.mean([LOSS[k] for k in range(len(SODA)) if k not in UP]))
CROSS = (FLAT - FIT.intercept) / FIT.slope               # g of soda where the two lines meet
COUNT = CROSS / molar("NaHCO3") / (ACID_G / molar("C6H8O7"))              # units of soda for one unit of acid

# The numbers that the page of the lab gives.
assert LOSS == (0.97, 1.99, 3.02, 3.26, 3.24, 3.01)
assert START == (124.57, 126.74, 127.70, 129.56, 132.81, 128.21) and END == (123.60, 124.75, 124.68, 126.30, 129.57, 125.20)
assert round(float(np.mean(GAP)), 2) == -0.14 and round(float(np.std(GAP, ddof=1)), 2) == 0.04
assert (round(FIT.slope, 2), round(FLAT, 2), round(CROSS, 1), round(COUNT, 2)) == (0.51, 3.25, 6.5, 2.97)
assert max(abs(g / promise(m)) for m, g in zip(SODA, GAP, strict=True)) < 0.10
WET = 5.00 / (molar("C6H8O7") + molar("H2O"))          # mol, when the bag holds the acid with one water
assert (round(3 * WET * molar("CO2"), 2), round(3 * WET * molar("NaHCO3"), 1)) == (3.14, 6.0)
