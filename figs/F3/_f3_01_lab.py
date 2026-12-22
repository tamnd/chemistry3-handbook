"""The simulated numbers of the home lab in F3, Chapter 1: 60 drops on two scales, and three people who read a jug.

All random numbers come from one fixed seed each. The text and the table of the lab print what stands in the asserts.
"""

import math
import random

DROP, DROP_SCATTER, DROPS = 0.048, 0.003, 60           # g; how much one drop differs from the next is a guess
START = 142.33                                         # g, cup and water

_g = random.Random(11)
MASS = [START]
for _ in range(DROPS):
    MASS.append(MASS[-1] + _g.gauss(DROP, DROP_SCATTER))


def shown(m, step):
    """The display of a scale that rounds."""
    return math.floor(m / step + 0.5) * step


def jumps(step):
    """The numbers of the drops at which the display changes."""
    r = [round(shown(m, step), 1) for m in MASS]
    return [k for k in range(1, DROPS + 1) if r[k] != r[k - 1]]


COARSE, FINE = jumps(1), jumps(0.1)

# Three people read ten levels in a jug, in steps of the jug. Each has a habit and a scatter.
PEOPLE = ("first", "second", "third")
HABIT, HAND, LEVELS = (0.10, -0.05, 0.00), 0.06, 10
_h = random.Random(5)
READINGS = []
for _ in range(LEVELS):
    _true = _h.uniform(4, 8)
    READINGS.append([round(_true + b + _h.gauss(0, HAND), 1) for b in HABIT])
OFF = [[r[p] - sum(r) / 3 for r in READINGS] for p in range(3)]           # how far each person lies from the mean of the three
OFF_MEAN = [sum(v) / LEVELS for v in OFF]
