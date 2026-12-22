"""The simulated readings of the unknown white powder, for the problem of P2, Chapter 1 and its solution."""

import random

import numpy as np
from _p2_01 import KEPT, molar

rnd = random.Random(1)
MASS = [1.0, 2.0, 3.0, 4.0, 5.0]                                                                # g of the powder
LOSS = [round(m * molar("CO2") / molar("Na2CO3") - KEPT + rnd.gauss(0, 0.01), 2) for m in MASS]             # g of gas
SLOPE, CUT = (float(x) for x in np.polyfit(MASS, LOSS, 1))
PART = {s: molar("CO2") / molar(s) for s in ("CaCO3", "Na2CO3", "K2CO3")}
assert [round(x, 3) for x in PART.values()] == [0.440, 0.415, 0.318]
assert LOSS == [0.28, 0.69, 1.1, 1.5, 1.92]
assert (round(SLOPE, 3), round(CUT, 2)) == (0.409, -0.13)
