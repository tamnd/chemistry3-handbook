"""Shared by the figures of F3, Chapter 13, from section 13.4 on: the misses of the fifteen distances and what honest limits would do.

The fifteen distances come from _f3_13.py. The numbers that the text gives are checked here with an `assert`.
"""

import math

from _f3_13 import AU, HOLDS, IN_OLD, OFF, SUN

KM = 1609.344                                                               # thousand km in a million miles
MISS = [abs(v - AU) * KM for _, _, v, _, _ in SUN]                          # distance from the fixed length, thousand km
HALF = [(high - low) / 2 * KM for _, _, _, low, high in SUN]                # half width of the limits, thousand km
EARLY = (sum(MISS[:5]) / 5, sum(HALF[:5]) / 5)
LATE = (sum(MISS[-5:]) / 5, sum(HALF[-5:]) / 5)
assert (round(EARLY[0]), round(LATE[0]), round(EARLY[1]), round(LATE[1], 1)) == (201, 83, 58, 6.4)
assert round(EARLY[0] / LATE[0], 1) == 2.4 and round(EARLY[1] / LATE[1]) == 9

ONE_SIGMA = math.erf(1 / math.sqrt(2))                                      # share of errors inside one standard uncertainty
NEXT_INSIDE = math.erf(0.5)                                                 # two honest results with equal bars: the second lies in the first bar
assert round(15 * ONE_SIGMA) == 10 and round(14 * NEXT_INSIDE) == 7 and sum(HOLDS) == 2 and sum(IN_OLD) == 0


def at_most(k, n, p):
    """The chance of at most k hits in n tries with the chance p for each."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


assert 50000 < 1 / at_most(2, 15, ONE_SIGMA) < 60000
STRETCH = sorted(abs(z) for z in OFF)[9]                                    # so many times longer, ten of the fifteen would hold
assert f"{STRETCH:.1f}" == "4.6"

__all__ = ["EARLY", "HALF", "KM", "LATE", "MISS", "NEXT_INSIDE", "ONE_SIGMA", "STRETCH", "at_most"]
