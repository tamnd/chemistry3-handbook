"""Shared by the figures of T6, Chapter 1: the numbers of the ideal vessels, and the small things that several figures draw.

Everything is computed here from the balances of the chapter, and an `assert` compares each printed number. Rates have no unit: a first-order
reaction has k = 1, so a volume is given in chances (k tau). `inverse` functions give c0/r at the conversion x, in units of 1/k.
"""

import math

from _t6 import BACK, FILL, GREY, MAIN, MARK, mol, rect, root, scatter, simpson, tint, words

from chb.figlib import FULL, figure  # noqa: F401  the figures take both from here


# ------------------------------------------------------------------------------------------ first and second order
def tank_x(kt):
    """The conversion of a stirred tank, first order."""
    return kt / (1 + kt)


def tube_x(kt):
    """The conversion of a tube, or of a batch after the same time, first order."""
    return 1 - math.exp(-kt)


def first(x):
    return 1 / (1 - x)


def second(x):
    return 1 / (1 - x) ** 2


def tank_need(inverse, x):
    """The rectangle: what a tank needs for the conversion x."""
    return x * inverse(x)


def tube_need(inverse, x, start=0.0):
    """The area: what a tube needs from the conversion start to x."""
    return simpson(inverse, start, x, 8000)


# ------------------------------------------------------------------------------------------ a reaction that makes its own helper
def helped(seed=0.01):
    """c0/r for A + B -> 2 B, r = k c_A c_B, when the share `seed` of the feed is B already. In units of 1/(k c), c of A and B together."""
    a0 = 1 - seed

    def inverse(x):
        left = a0 * (1 - x)
        return a0 / (left * (1 - left))

    return inverse


OWN = helped(0.01)
PAPER = helped(0.10)                                                          # the milder one of the paper lab
BEST = 1 - 0.5 / 0.99                                                         # the bottom of the valley, where A and B are equal


# ------------------------------------------------------------------------------------------ a reactant that is in its own way
def slowed(x, big=5.0):
    """c0/r for r = k c/(1 + K c)^2 with K c0 = big."""
    return (1 + big * (1 - x)) ** 2 / (1 - x)


# ------------------------------------------------------------------------------------------ a gas that grows
def gas_tank(x, grow=1.0):
    return x * (1 + grow * x) / (1 - x)


def gas_tube(x, grow=1.0):
    return (1 + grow) * math.log(1 / (1 - x)) - grow * x


# ------------------------------------------------------------------------------------------ every number that the chapter prints
def same(a, b, digits):
    assert round(a, digits) == b, (a, b)


same(tank_x(2), 0.667, 3)
same(tube_x(2), 0.865, 3)
for _x, _a, _b in ((0.5, 1.0, 0.69), (0.8, 4.0, 1.61), (0.9, 9.0, 2.30), (0.99, 99.0, 4.61), (0.999, 999.0, 6.91)):
    same(tank_need(first, _x), _a, 2)
    same(tube_need(first, _x), _b, 2)
for _x, _a, _b in ((0.9, 90, 9), (0.99, 9900, 99)):
    same(tank_need(second, _x), _a, 3)
    same(tube_need(second, _x) if _x < 0.95 else 1 / (1 - _x) - 1, _b, 3)
STAIRS = [0.8 ** n for n in range(11)]                                        # ten slices of 0.2, the rate of the start of each slice
LOWER = [1.2 ** -n for n in range(11)]                                        # the same with the rate of the end
same(1 - STAIRS[10], 0.893, 3)
same(1 - LOWER[10], 0.838, 3)
same(BEST, 0.495, 3)
same(tank_need(OWN, 0.5), 1.98, 2)
same(tube_need(OWN, 0.5), 4.62, 2)
same(tank_need(OWN, 0.9), 9.99, 2)
same(tube_need(OWN, 0.9), 6.80, 2)
same(tank_need(OWN, BEST), 1.96, 2)
same(tube_need(OWN, 0.9, BEST), 2.21, 2)
same(tank_need(OWN, BEST) + tube_need(OWN, 0.9, BEST), 4.17, 2)
same(slowed(0), 36, 6)
same(slowed(0.8), 20, 6)
same(tank_need(slowed, 0.8), 16.0, 6)
same(tube_need(slowed, 0.8), 21.6, 1)
same(gas_tank(0.6), 2.4, 6)
same(gas_tube(0.6), 1.23, 2)
same(-math.log(0.4), 0.92, 2)
GAS2 = root(lambda x: gas_tube(x) - 2, 0.01, 0.99)
same(GAS2, 0.747, 3)


# ------------------------------------------------------------------------------------------ things
def fmt(x, digits=2):
    return f"{x:.{digits}f}"


def hundred(c, x0, y0, reacted, step=0.24, r=0.085):
    """A square of a hundred molecules, with as many B as have reacted, from the bottom row up. The lower left corner is (x0, y0)."""
    for k in range(100):
        mol(c, x0 + step * (k % 10 + 0.5), y0 + step * (k // 10 + 0.5), "B" if k < reacted else "A", r=r)


def crowd(c, box, a, b, r=0.1, seed=3):
    """a molecules of A and b of B, spread over the box."""
    pts = scatter(a + b, *box, r=r, seed=seed)
    jump = next(j for j in (7, 11, 13, 17, 19) if math.gcd(j, a + b) == 1)
    for k, p in enumerate(pts):
        mol(c, *p, "A" if (k * jump) % (a + b) < a else "B", r=r)


def key(c, x, y, r=0.1, gap=1.3, row=False):
    """The key of the two molecules, with A at (x, y)."""
    mol(c, x, y, "A", r)
    words(c, x + 0.2, y, "A", pos="right", gap=0)
    q = (x + gap, y) if row else (x, y - 0.42)
    mol(c, *q, "B", r)
    words(c, q[0] + 0.2, q[1], "B", pos="right", gap=0)


def person(c, x, y, s=1.0, colour=GREY):
    c.circle((x, y + 1.05 * s), 0.17 * s, color=colour, width=1.0, fill=tint(colour, 0.7))
    c.path([(x - 0.2 * s, y), (x - 0.24 * s, y + 0.62 * s), (x - 0.12 * s, y + 0.82 * s), (x + 0.12 * s, y + 0.82 * s), (x + 0.24 * s, y + 0.62 * s), (x + 0.2 * s, y)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.7))


__all__ = ["BACK", "BEST", "FILL", "FULL", "GAS2", "LOWER", "MAIN", "MARK", "OWN", "PAPER", "STAIRS", "crowd", "figure", "first", "fmt", "gas_tank", "gas_tube", "helped", "hundred", "key", "person", "rect", "same", "second", "slowed", "tank_need", "tank_x", "tube_need", "tube_x"]
