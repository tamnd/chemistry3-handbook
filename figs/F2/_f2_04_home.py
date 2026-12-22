"""The simulated numbers of the home lab of F2, Chapter 4: ten pours with a jug and five runs of ten strokes with a syringe.

The jug is that of _f2_04_pours.py: 100 mm wide, with its line 2.4 mL too low. The eye is level, with a slip of up to 0.2 mm, and the hand slips by up to 0.3 mm. A stroke of the syringe has a mean of 9.94 g and a spread of 0.10 g. The scale shows 99.7 g for 100 mL of water in a warm room.
"""

import random

from _f2_04_judge import air, middle, water
from _f2_04_pours import MM

TRUE = 99.7


def shown(t):
    """What a scale shows for 100 mL of water at t degrees Celsius, in g."""
    return 100 * (water(t) - air(t)) / (1 - air(t) / 8.0)


assert [round(shown(t), 1) for t in (18, 22, 26)] == [99.8, 99.7, 99.6]

_r = random.Random(14)
JUG = [round((100 - 2.4 + MM * (_r.uniform(-0.2, 0.2) + _r.uniform(-0.3, 0.3))) * TRUE / 100, 1) for _ in range(10)]
STROKES = [[_r.gauss(9.94, 0.10) for _ in range(10)] for _ in range(5)]
RUNS = [round(sum(v), 1) for v in STROKES]
ONE = [round(x, 2) for x in STROKES[0]]

# The numbers that the lab page prints.
assert [round(x, 1) for x in middle(JUG)] == [97.4, 1.6] and round(middle(JUG)[0] - TRUE, 1) == -2.3
assert round(middle(RUNS)[0], 1) == 99.3 and round(middle(RUNS)[1], 2) == 0.34 and round(middle(RUNS)[0] - TRUE, 1) == -0.4
assert round(middle(ONE)[1], 2) == 0.08 and round(middle(ONE)[1] * 10 ** 0.5, 2) == 0.25
assert 4.6 < (TRUE - middle(JUG)[0]) / (middle(JUG)[1] / 10 ** 0.5) < 4.8
assert round((TRUE - middle(RUNS)[0]) / (middle(RUNS)[1] / 5 ** 0.5), 1) == 2.4
assert round(100 * middle(JUG)[0] / TRUE, 1) == 97.7 and [round(sum(v)) for v in STROKES] == [100, 99, 100, 99, 99]
