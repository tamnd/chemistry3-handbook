"""Shared by the figures of P1, Sections 11.3 to 11.6: a lone pair that pushes more than a bond, and the measured angles.

Four points on a ball of radius 1. A pair of points at the distance r has the score 1/r, times w for each lone pair in it.
"""

import numpy as np

from chb.figlib import domains, molecules


def _best(f, lo, hi):
    """The place of the least value of f between lo and hi, by thirds."""
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return (lo + hi) / 2


def one_pair(w, power=1):
    """The angle between two of the three bonds beside one lone pair, in degrees."""
    def score(t):                                           # t is the angle from the lone pair to a bond
        return 3 * w / (2 * np.sin(t / 2)) ** power + 3 / (np.sqrt(3) * np.sin(t)) ** power
    t = _best(score, np.radians(95), np.radians(125))
    return float(np.degrees(2 * np.arcsin(np.sqrt(3) * np.sin(t) / 2)))


def two_pairs(w, power=1):
    """The angle between the two bonds beside two lone pairs, in degrees."""
    def score(b, a):                                        # half of the angle of the bonds, half of that of the pairs
        return (2 * np.sin(b)) ** -power + w * w * (2 * np.sin(a)) ** -power + 4 * w * (2 + 2 * np.cos(a) * np.cos(b)) ** (-power / 2)

    def pairs(b):
        return _best(lambda a: score(b, a), np.radians(40), np.radians(85))
    b = _best(lambda b: score(b, pairs(b)), np.radians(30), np.radians(70))
    return float(np.degrees(2 * b))


def fit(angle, power=1):
    """How many times as hard as a bond a lone pair must push to give this angle beside one lone pair."""
    lo, hi = 1.0, 6.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if one_pair(mid, power) > angle else (lo, mid)
    return (lo + hi) / 2


AMMONIA = molecules.structure("structures/ammonia.yaml")
WATER = molecules.structure("structures/water.yaml")
METHANE = molecules.structure("structures/methane.yaml")
NH3 = domains.angle(AMMONIA, 2, 1, 3)
H2O = domains.angle(WATER, 2, 1, 3)
CH4 = domains.angle(METHANE, 2, 1, 3)
assert (round(CH4, 2), round(NH3, 2), round(H2O, 2)) == (109.47, 106.67, 104.48)

# The numbers of the text.
assert abs(one_pair(1) - 109.47) < 0.01 and abs(two_pairs(1) - 109.47) < 0.01
W = fit(NH3)
assert round(W, 2) == 1.25 and round(two_pairs(W), 1) == 104.4
assert all(104.1 < two_pairs(fit(NH3, p), p) < 104.4 for p in (2, 6, 12))
