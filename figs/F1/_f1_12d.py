"""Shared by the figures of the problems of F1, Chapter 12. The numbers of the problems and of their solutions are computed here."""

import math

from _f1_12 import partial, root
from _f1_12c import exact, full, short, split

FOUR = {"A": (4.76, 0.1), "B": (2.0, 0.01), "C": (3.16, 1.0), "D": (9.25, 1e-5)}      # pKa and mol/L of the four solutions
_off = {n: short(10 ** -p, c) / full(10 ** -p, c) - 1 for n, (p, c) in FOUR.items()}
assert {n: round(100 * v, 1) for n, v in _off.items()} == {"A": 0.7, "B": 61.8, "C": 1.3, "D": -40.0}
assert {n: round(40 * split(10 ** -p, c), 1) for n, (p, c) in FOUR.items() if n != "D"} == {"A": 0.5, "B": 24.7, "C": 1.0}

# the made-up bond of prob-well: kJ/mol, 1/pm
DEEP, NARROW = 400, 0.019


def well(x):
    return DEEP * (1 - math.exp(-NARROW * x)) ** 2


assert [round(well(x), 1) for x in (-10, 10)] == [17.5, 12.0]
KS = 2 * DEEP * NARROW ** 2
UNIT = 1e3 / 6.02214076e23 / 1e-24
assert (round(KS, 3), round(UNIT), round(KS * UNIT)) == (0.289, 1661, 480) and round(2 * 14.75 / 100 * UNIT) == 490

# molybdenum-99 (lnhb)
MO = math.log(2) / 2.7479      # 1/d
assert (round(MO, 3), round(24 * math.sqrt(0.02) / MO, 1), round(24 * 0.135 / MO, 1)) == (0.252, 13.5, 12.8)


def twice(x):
    """The miss of 1 + x + x^2/2 for the exponential, in units of x^3/6."""
    if x < 0.02:
        return 1 + x / 4 + x * x / 20
    return (math.exp(x) - 1 - x - x * x / 2) / (x ** 3 / 6)


assert [round(twice(x), 2) for x in (0.1, 0.5, 1, 2)] == [1.03, 1.14, 1.31, 1.79] and round(root(lambda x: twice(x) - 2, 1, 4), 2) == 2.32


def excess(n):
    """The true share of A when the simple formula says one half; the two partners start as 1 and n."""
    q = 2 ** (1 - 1 / n)
    return (1 - 1 / n) / (q - 1 / n)


def excess_steps(n, parts=100000):
    """The same by small steps through time, as a second way."""
    a, h = 1.0, math.log(2) / parts
    for _ in range(parts):
        rate = a * (1 - (1 - a) / n)
        mid = a - h * rate / 2
        a -= h * mid * (1 - (1 - mid) / n)
    return a


assert all(abs(excess(n) - excess_steps(n, 4000)) < 1e-6 for n in (10, 40, 100))
assert [round(excess(n), 4) for n in (10, 20, 40)] == [0.5096, 0.5048, 0.5024] and round(2 ** -0.9, 3) == 0.536
_first = [0.5 * math.exp((math.log(2) - 0.5) / n) for n in (10, 20)]
assert [round(x, 4) for x in _first] == [0.5098, 0.5049]
assert excess(19) / 0.5 - 1 > 0.01 > excess(20) / 0.5 - 1

# the steps for an acid: everything in parts of c, for the share f
for _f in (0.5, 0.8):
    _k = _f ** 2 / (1 - _f)
    assert math.isclose(exact(_k, 1), _f)
assert math.isclose((1 - 2 / 3) / (2 / 3) ** 2, 0.75)

# far from the point: how many terms for 1 percent at kt = 5
assert [round(100 * (partial(5, n) / math.exp(-5) - 1), 1) for n in (18, 19, 20, 21)] == [-7.0, 1.9, -0.5, 0.1]
