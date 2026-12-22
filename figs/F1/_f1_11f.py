"""Shared by the figures of F1, Chapter 11, home lab and misconceptions: 25 simulated throws of 20 coins, and many such labs."""

import math
import random

from _f1_11b import COINS20

SEED = 1


def lab(seed, throws=25, coins=20):
    """The heads of one lab: `throws` throws of `coins` coins."""
    rng = random.Random(seed)
    return [sum(rng.random() < 0.5 for _ in range(coins)) for _ in range(throws)]


def sample(values):
    """(mean, standard deviation of a sample)."""
    m = sum(values) / len(values)
    return m, math.sqrt(sum((v - m) ** 2 for v in values) / (len(values) - 1))


OURS = lab(SEED)
assert OURS[:10] == [11, 15, 7, 9, 5, 9, 14, 11, 10, 10] and sum(OURS) == 246
assert f"{sample(OURS)[0]:.1f} {sample(OURS)[1]:.1f} {sum(8 <= x <= 12 for x in OURS)} {OURS.count(10)}" == "9.8 2.3 18 3"
FIVES = [sum(OURS[i:i + 5]) for i in range(0, 25, 5)]
assert FIVES == [47, 54, 50, 54, 41] and f"{sample(FIVES)[1]:.1f}" == "5.4"
assert round(25 * sum(COINS20[8:13])) == 18 and round(25 * COINS20[10], 1) == 4.4
_MANY = [lab(1000 + i) for i in range(3000)]


def two_of_three(values):
    """The range that holds the middle two thirds of the values."""
    v = sorted(values)
    return v[len(v) // 6], v[5 * len(v) // 6]


LABS = [sample(x) for x in _MANY]
assert [f"{x:.1f}" for x in (*two_of_three([m for m, _ in LABS]), *two_of_three([s for _, s in LABS]))] == ["9.6", "10.4", "1.9", "2.5"]
assert two_of_three([sum(8 <= x <= 12 for x in o) for o in _MANY]) == (16, 21) and two_of_three([o.count(10) for o in _MANY]) == (3, 6)
