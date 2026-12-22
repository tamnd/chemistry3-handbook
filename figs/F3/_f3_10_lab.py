"""The simulated coins of lab:odd-coins and the two ways of lab:odd-flour, shared by the lab figures of F3, Chapter 10."""

import math
import random

from _f3_10 import FLOUR, farthest, limit, mad, mean, median, near, stdev


def _coins():
    """Twenty cents of the United States: three from before 1982 and seventeen from after it, each with a scatter of 0.03 g."""
    draw = random.Random(1)
    years = sorted(draw.sample(range(1966, 1982), 3) + [draw.randrange(1983, 2023) for _ in range(17)])
    draw.shuffle(years)
    return [(y, round(draw.gauss(3.11 if y < 1982 else 2.50, 0.03), 2)) for y in years]


COINS = _coins()
MASS = [m for _, m in COINS]
OLD = [m for y, m in COINS if y < 1982]
NEW = [m for y, m in COINS if y > 1982]
WIDTH = 1.4826 * mad(MASS)
# The numbers that the lab prints.
assert sorted(y for y, _ in COINS)[:3] == [1970, 1975, 1979] and sorted(OLD) == [3.06, 3.06, 3.10] and (min(NEW), max(NEW)) == (2.42, 2.57)
assert near(mean(MASS), 2.58, 2) and near(stdev(MASS), 0.22, 2) and near(median(MASS), 2.495, 6) and near(mad(MASS), 0.03, 6)
assert near(WIDTH, 0.044, 3) and near(farthest(MASS), 2.40, 2) and near(limit(20), 2.71, 2)
assert near(mean(NEW), 2.49, 2) and near(stdev(NEW), 0.043, 3) and near(mean(OLD), 3.07, 2) and near(stdev(OLD), 0.023, 3)
assert min((m - median(MASS)) / WIDTH for m in OLD) > 12 and near((3.06 - 2.495) / WIDTH, 12.7, 1)

# ------------------------------------------------------------------------------------------ the limited vote
REACH = 1.5


def pulled(d, m, s):
    """Each value beyond 1.5 s from m is set to that border."""
    return [min(max(x, m - REACH * s), m + REACH * s) for x in d]


def limited(d, rounds=60):
    """The middles of the rounds, the first one the median. The width stays that of the MAD."""
    m, s = median(d), 1.4826 * mad(d)
    out = [m]
    for _ in range(rounds):
        m = mean(pulled(d, m, s))
        out.append(m)
    return out


ROUNDS = limited(FLOUR)
assert [round(m, 3) for m in ROUNDS[:4]] == [3.385, 3.255, 3.219, 3.210] and near(ROUNDS[-1], 3.207, 3)
_s = 1.4826 * mad(FLOUR)
assert near(ROUNDS[-1] - REACH * _s, 2.42, 2) and near(ROUNDS[-1] + REACH * _s, 4.00, 2)
assert sorted(x for x in FLOUR if abs(x - ROUNDS[-1]) > REACH * _s) == [2.2, 2.2, 2.4, 2.4, 5.28, 28.95]


# ------------------------------------------------------------------------------------------ draw from the table again and again
def again(n, seed=1):
    """n lists of 24, each drawn from the flour with every value put back; their means, medians and limited middles."""
    draw = random.Random(seed)
    lists = [[draw.choice(FLOUR) for _ in FLOUR] for _ in range(n)]
    return lists


LISTS = again(4000)
MEANS = [mean(d) for d in LISTS]
MEDIANS = [median(d) for d in LISTS]
LIMITED = [limited(d, 25)[-1] if mad(d) else median(d) for d in LISTS]
COPIES = [sum(x > 28 for x in d) for d in LISTS]
assert abs(stdev(MEANS) - stdev(FLOUR) * math.sqrt(23 / 24) / math.sqrt(24)) < 0.05          # the exact scatter of such a mean, 1.06
assert abs(sum(k == 0 for k in COPIES) / len(COPIES) - (23 / 24) ** 24) < 0.02                 # 36 percent of the lists miss the 28.95
assert near((23 / 24) ** 24, 0.36, 2) and near(stdev(MEDIANS), 0.19, 2) and near(stdev(LIMITED), 0.14, 2)

__all__ = ["COINS", "COPIES", "LIMITED", "MASS", "MEANS", "MEDIANS", "NEW", "OLD", "REACH", "ROUNDS", "WIDTH", "pulled"]
