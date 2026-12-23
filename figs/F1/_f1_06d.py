"""Shared by the figures of F1, Section 6.5: the sum of squares of five points as a surface over the constant and the slope of a line.

The five points are those of F3, Chapter 9: milligrams of vitamin C and seconds, from Table 1 of kerr2019, rounded.
"""

import numpy as np

X = np.array([42, 56, 83, 111, 167], float)
Y = np.array([46, 72, 120, 161, 227], float)
N, SX, SY, SXX, SXY = len(X), X.sum(), Y.sum(), (X * X).sum(), (X * Y).sum()
assert (SX, SY, SXX, SXY) == (459, 626, 51999, 71704)
MEAN = X.mean()


def total(a, b):
    """The sum of the squares in s² for the line y = a + b x."""
    return float(((Y - a - b * X) ** 2).sum())


BEST_B = (N * SXY - SX * SY) / (N * SXX - SX ** 2)
BEST_A = (SY - BEST_B * SX) / N
BEST_C = BEST_A + BEST_B * MEAN                    # the height at the mean of x
LEAST = total(BEST_A, BEST_B)
assert (round(BEST_A, 1), round(BEST_B, 4), round(BEST_C, 1), round(LEAST)) == (-7.3, 1.4435, 125.2, 223)
_fit = np.polyfit(X, Y, 1)                         # the same line a second way
assert abs(_fit[0] - BEST_B) < 1e-9 and abs(_fit[1] - BEST_A) < 1e-9


def flat_a(b):
    """The constant at which the slope with the constant is zero, for one b."""
    return (SY - b * SX) / N


def flat_b(a):
    """The slope of the line at which the slope with b is zero, for one a."""
    return (SXY - a * SX) / SXX
