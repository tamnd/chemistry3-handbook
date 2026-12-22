"""Shared by the figures of F1, Chapter 11, Section 11.5: the bell curve, the walk, and the spots of a strip of paper."""

import math

from _f1_11b import CELL, COINS100, FLASHES, INTERVALS, IONS, poisson


def bell(d, sigma):
    """The height of the bell curve at the distance d from its middle, for a step of one."""
    return math.exp(-d * d / (2 * sigma * sigma)) / (sigma * math.sqrt(2 * math.pi))


assert [f"{100 * COINS100[50 + d]:.2g}" for d in (0, 5, 10, 20)] == ["8", "4.8", "1.1", "0.0023"]
assert [f"{100 * bell(d, 5):.2g}" for d in (0, 5, 10, 20)] == ["8", "4.8", "1.1", "0.0027"]
assert f"{100 * COINS100[50]:.2f} {100 * bell(0, 5):.2f}" == "7.96 7.98"


def coins(n, k):
    """The chance of k heads in n throws, for a large n."""
    return math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) - n * math.log(2))


assert f"{100 * coins(10000, 5000):.2f} {100 * bell(0, 50):.2f} {100 * coins(10000, 5036):.2f} {100 * bell(36, 50):.2f}" == "0.80 0.80 0.62 0.62"

# the flashes and the ions against a bell with the same mean and spread
RARE = poisson(FLASHES, 60)
assert [round(2608 * RARE[0]), INTERVALS[0], round(2608 * bell(FLASHES, math.sqrt(FLASHES)))] == [54, 57, 76]
assert f"{2608 * sum(RARE[11:]):.1f} {sum(INTERVALS[11:])} {2608 * sum(bell(k - FLASHES, math.sqrt(FLASHES)) for k in range(11, 40)):.1f}" == "5.8 6 0.9"
assert all(abs(CELL[k] / bell(k - IONS, math.sqrt(IONS)) - 1) < 0.10 for k in range(22, 40))

SWIFT, SLOW = 0.5, 0.4                    # the share of the time in the liquid, for two dyes
assert [round(n * (SWIFT - SLOW) / math.sqrt(n * SWIFT * (1 - SWIFT)), 1) for n in (100, 400, 1600)] == [2.0, 4.0, 8.0]
