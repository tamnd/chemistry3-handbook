"""Shared by the figures of the two labs of S13, Chapter 7: the simulated drops on the target."""

import math
import random


def _drops(count=60, miss=4.8, seed=33):
    """Simulated drops, in cm from the point, with a miss of about 5 cm in each of two directions."""
    rnd = random.Random(seed)
    return [(rnd.gauss(0, miss), rnd.gauss(0, miss)) for _ in range(count)]


DROPS = _drops()
RING = 3.0                                                                       # cm
AREA = [math.pi * RING ** 2 * (2 * k - 1) for k in range(1, 6)]                  # cm²


def hits(drops=DROPS):
    """The hits in rings 1 to 5, and outside."""
    out = [0] * 6
    for u, v in drops:
        out[min(5, int(math.hypot(u, v) / RING))] += 1
    return out


# The numbers of the text of the lab.
assert hits() == [12, 20, 17, 8, 3, 0] and [round(a) for a in AREA] == [28, 85, 141, 198, 254]
CLOSE = [100 * n / a for n, a in zip(hits(), AREA, strict=False)]
assert [round(q) for q in CLOSE] == [42, 24, 12, 4, 1]

__all__ = ["AREA", "CLOSE", "DROPS", "RING", "hits"]
