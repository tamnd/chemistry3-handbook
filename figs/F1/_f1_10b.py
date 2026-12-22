"""Shared by the figures of F1, Sections 10.3 and 10.4: the sums of sines, the line of a fading tone and the spectrum of ethanol."""

import math

import numpy as np

from _f1_10 import CH2, CH3, LINES, QUARTET, TRIPLET, line


def square(theta, n):
    """The sum of the first n sines of the square wave between -1 and +1."""
    return 4 / math.pi * sum(np.sin((2 * k + 1) * theta) / (2 * k + 1) for k in range(n))


SHARES = [4 / math.pi / (2 * k + 1) for k in range(5)]
assert [round(a, 3) for a in SHARES] == [1.273, 0.424, 0.255, 0.182, 0.141]
assert [round(float(square(math.pi / 2, n)), 3) for n in (1, 2, 3, 4, 50)] == [1.273, 0.849, 1.103, 0.922, 0.994]


def real_part(x):
    return 1 / (1 + np.asarray(x, float) ** 2)


def imaginary_part(x):
    x = np.asarray(x, float)
    return -x / (1 + x ** 2)


assert real_part(1) == 0.5 and round(float(real_part(10)), 3) == 0.010
assert [round(1 / (math.pi * t), 2) for t in (0.5, 0.1, 0.02)] == [0.64, 3.18, 15.92]

# With a time of fading of 0.1 s the lines of a group are still apart, and with 0.02 s each group is one hump.


def tops(group, centre, tau):
    nu = np.linspace(centre - 30, centre + 30, 6001)
    y = line(nu, group, tau).real
    return int(np.sum((y[1:-1] > y[:-2]) & (y[1:-1] > y[2:])))


assert [tops(QUARTET, CH2, t) for t in (0.5, 0.1, 0.02)] == [4, 4, 1] and [tops(TRIPLET, CH3, t) for t in (0.5, 0.1, 0.02)] == [3, 3, 1]

# The area under the real part is half of the signal at the start, 5/2 in all, 1 and 3/2 for the groups.
_x = np.linspace(-4e4, 4e4, 8_000_001)
assert all(abs(float(np.sum(real_part(_x)) * (_x[1] - _x[0])) - math.pi) < 1e-3 for _ in (0,))
assert sum(a for _, a in LINES) == 5
