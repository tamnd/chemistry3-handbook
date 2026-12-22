"""Water as the judge of a tool: its density, the push of the air, and the four rows of simulated pours of F2, Section 4.6.

The density is the formula of Tilton and Taylor, and the air is that of a room at 760 mm of mercury and 40 % humidity, both as in Lembeck 1974.
"""

import math
import random

from _f2_04_pours import MM, POURS

STEEL_DENSITY = 8.0         # g/mL, the weights that a balance is set with


def water(t):
    """The density of water at t degrees Celsius, in g/mL."""
    return 0.999973 * (1 - (t - 3.9863) ** 2 / 508929.2 * (t + 288.9414) / (t + 68.12963))


def air(t, b=760.0, u=40.0):
    """The density of the air of a room, in g/mL."""
    return (0.464554 * b - u * (0.00252 * t - 0.020582)) / (1000 * (t + 273.16))


def volume(shown, t, weights=STEEL_DENSITY):
    """The volume of water in mL from what a balance shows in g."""
    return shown * (1 - air(t) / weights) / (water(t) - air(t))


assert [round(water(t), 4) for t in (15, 20, 22, 25)] == [0.9991, 0.9982, 0.9978, 0.9970]
assert abs(water(22) - 0.99777) < 5e-6 and abs(volume(24.93, 22) - 25.01) < 0.005
assert abs(volume(9.966, 23.4, 8.3909) - 10.001) < 0.0011         # the example of the NBS, Circular 602, page 10


def row(eye, hand, seed, n=10):
    """Ten pours to the line of the jug. eye and hand are the largest slips in mm."""
    r = random.Random(seed)
    return [round((100 - 2.4 + MM * (r.uniform(-eye, eye) + r.uniform(-hand, hand))) * 0.998) for _ in range(n)]


def middle(v):
    m = sum(v) / len(v)
    return m, math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


ROWS = [("as before", POURS), ("eye level, card", row(0.2, 0.3, 3)), ("and a dropper", row(0.2, 0.05, 3)), ("a flask", [100] * 10)]
