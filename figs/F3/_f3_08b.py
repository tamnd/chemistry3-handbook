"""Shared by the figures of F3, Section 8.7 and Section 8.8: how often two groups of readings show a gap that is there."""

import math

from _f3_08 import limit_of_t


def below(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


def found(n, gap):
    """The share of experiments with P below 0.05: two groups of n readings, and a true gap in units of the scatter."""
    nu, shift = 2 * n - 2, gap * math.sqrt(n / 2)
    limit = limit_of_t(0.05, nu)
    front = math.log(2) + nu / 2 * math.log(nu / 2) - math.lgamma(nu / 2)
    total, step = 0.0, 0.002
    for k in range(1, 1500):                      # r is the found scatter divided by the true one
        r = k * step
        total += math.exp(front + (nu - 1) * math.log(r) - nu * r * r / 2) * step * (below(shift - limit * r) + below(-shift - limit * r))
    return total


def needed(gap):
    n = max(2, int(2 * 2.8 ** 2 / gap ** 2) - 1)
    while found(n, gap) < 0.80:
        n += 1
    return n
