"""Shared by the figures of F5, Chapter 10: the dice of the programs, written a second time in Python.

`Dice` is the generator PCG of the Go library math/rand/v2, rebuilt from its rule: multiply, add, keep the rest of the division by
2 to the power 128, and then mix the digits. With the same seed it gives the same numbers as the Go programs in examples/F5, so a
picture shows the very run that the page prints. The three programs of the chapter stand here again in their own words.
"""

import math

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

FINE = "footnotesize"
UPPER, LOWER = "#B45309", "#1D4ED8"
LN2 = math.log(2)
BIG, WORD = (1 << 128) - 1, (1 << 64) - 1
TIMES = (2549297995355413924 << 64) | 4865540595714422341
PLUS = (6364136223846793005 << 64) | 1442695040888963407


class Dice:
    def __init__(self, seed):
        self.state = seed << 64

    def next(self):
        """A number from 0 up to, but not including, 1."""
        self.state = (self.state * TIMES + PLUS) & BIG
        hi, lo = self.state >> 64, self.state & WORD
        hi ^= hi >> 32
        hi = hi * 0xDA942042E4DD58B5 & WORD
        hi ^= hi >> 48
        hi = hi * (lo | 1) & WORD
        return (hi & ((1 << 53) - 1)) / (1 << 53)


def rule(start, a, c, m):
    """The numbers of a remainder rule from start until one comes for the second time."""
    out, seen = [start], {start}
    while (x := (a * out[-1] + c) % m) not in seen:
        out.append(x)
        seen.add(x)
    return out, x


def steps(n, count, chance, dice):
    """The copies left after each step, when each copy that is left goes with the given chance."""
    left = [n]
    for _ in range(count):
        n -= sum(dice.next() < chance for _ in range(n))
        left.append(n)
    return left


def decay(n, k, dice):
    """The time of each event, from one event to the next."""
    t, out = 0.0, []
    while n:
        t += -math.log(1 - dice.next()) / (n * k)
        out.append(t)
        n -= 1
    return out


def ladder(levels, gap, moves, dice, keep_all=False):
    """The share of the moves after which the molecule stands on each level. A step off the ladder is refused."""
    level, seen = 0, [0] * levels
    for _ in range(moves):
        new = level + (1 if dice.next() < 0.5 else -1)
        if 0 <= new < levels:
            climb = (new - level) * gap
            if keep_all or climb <= 0 or dice.next() < math.exp(-climb):
                level = new
        seen[level] += 1
    return [s / moves for s in seen]


def two_levels(gap, moves, dice, keep_all=False, record=None):
    """The share of the moves after which the molecule stands on the upper of two levels."""
    level, up = 0, 0
    for _ in range(moves):
        climb = gap if level == 0 else -gap
        if keep_all or climb <= 0 or dice.next() < math.exp(-climb):
            level = 1 - level
        up += level
        if record is not None:
            record.append(level)
    return up / moves


def chances(n=30, p=0.5):
    """The chance that exactly 0, 1, ... n of n copies are left, when each is left with the chance p."""
    return [math.comb(n, j) * p**j * (1 - p)**(n - j) for j in range(n + 1)]


def mean_spread(xs):
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m)**2 for x in xs) / (len(xs) - 1))


__all__ = ["BAD", "CHOSEN", "FINE", "GOOD", "LN2", "LOST", "LOWER", "RAW", "STRUT", "UPPER", "Dice", "chances", "decay", "ladder", "mean_spread", "page", "rule", "steps", "tint", "two_levels"]
