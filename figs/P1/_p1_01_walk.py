"""One simulated walk of a grain in a plane, for Chapter 1 of P1: 8 intervals of 30 s with 100 kicks in each, in micrometres. The
moving figure interactive/look-closer makes the same walk from the same numbers."""

import math

KICKS, INTERVALS, TYPICAL = 100, 8, 6.0                    # kicks in 30 s, intervals, and the typical distance in um


def plane_walk(seed=47):
    """The places after each kick. The random numbers are those of Park and Miller, so that a page can make them too."""
    n, spread, walk = seed, TYPICAL / math.sqrt(2 * KICKS), [(0.0, 0.0)]
    for _ in range(INTERVALS * KICKS):
        n = n * 48271 % 2147483647
        r = spread * math.sqrt(-2 * math.log(n / 2147483647))
        n = n * 48271 % 2147483647
        a = 2 * math.pi * n / 2147483647
        walk.append((walk[-1][0] + r * math.cos(a), walk[-1][1] + r * math.sin(a)))
    return walk
