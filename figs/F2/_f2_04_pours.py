"""The ten simulated pours of the opening of F2, Chapter 4.

A jug is 100 mm wide inside, so one millimetre of height is 7.85 mL. Its line for 100 mL is a little too low, 2.4 mL. The eye misses the line by up to 0.5 mm on either side, and the hand stops up to 0.3 mm too early or too late. The scale shows whole grams. A millilitre of water has 0.998 g.
"""

import math
import random

MM = math.pi * 5.0 ** 2 / 10          # millilitres in one millimetre of the jug


def pours(seed=14, n=10):
    r = random.Random(seed)
    return [round((100 - 2.4 + MM * (r.uniform(-0.5, 0.5) + r.uniform(-0.3, 0.3))) * 0.998) for _ in range(n)]


POURS = pours()
MEAN = sum(POURS) / len(POURS)
S = math.sqrt(sum((g - MEAN) ** 2 for g in POURS) / (len(POURS) - 1))
assert POURS == [95, 101, 94, 100, 97, 98, 93, 100, 97, 97] and abs(MEAN - 97.2) < 1e-9 and abs(S - 2.66) < 0.005
assert abs(MM - 7.85) < 0.005
