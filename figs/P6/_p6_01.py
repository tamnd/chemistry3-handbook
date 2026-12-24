"""Shared by the figures of P6, Chapter 1: the counts, the chances and the small things that come back on its pages.

Each number that the text gives and a figure shows is computed here or in the figure, and an `assert` compares the two.
"""

import math
import random
from collections import Counter
from math import comb, exp, factorial, lgamma, log, sqrt

from _p6 import BACK, ENERGY, FACTOR, GREY, MANY, MARK, MEASURED, ODD, STORE, WAY, bead, box, measured, page, square, tint

from chb.figlib import FILL, FULL, WIDE
from chb.figlib import physics as pl

SMALL = "footnotesize"


# ---------------------------------------------------------------------------------------------- counting
def ways(*counts):
    """The number of ways of marked things over states, N! / (n1! n2! ...)."""
    w = factorial(sum(counts))
    for n in counts:
        w //= factorial(n)
    return w


def ln_ways(*counts):
    """The same as a logarithm, for large numbers."""
    return lgamma(sum(counts) + 1) - sum(lgamma(n + 1) for n in counts)


def chance(n, k):
    """The chance of k marks among n fair squares."""
    return comb(n, k) / 2**n


def shares_sum(p):
    """The sum -p ln p over the shares."""
    return -sum(x * log(x) for x in p if x > 0)


def dice_sums(n):
    """The chance of each sum of n dice, as a list that begins with the sum n."""
    p = [1.0]
    for _ in range(n):
        q = [0.0] * (len(p) + 5)
        for i, x in enumerate(p):
            for j in range(6):
                q[i + j] += x / 6
        p = q
    return p


assert (ways(3, 2), ways(5), ways(2, 2, 1), ways(4, 1)) == (10, 1, 30, 5)
assert (ways(5, 5), ways(8, 8), ways(4, 3, 2, 1)) == (252, 12870, 12600)


# ---------------------------------------------------------------------------------------------- drawing
def words(c, x, y, s, pos="center", color="ink", **kw):
    """Words at (x, y)."""
    c.text((x, y), s, pos=pos, color=color, **kw)


def rect(c, x0, y0, x1, y1, color="ink", fill=None, width=0.8, k=0.8, layer=None):
    """A rectangle; fill is a colour that is used as a tint."""
    kw = {} if layer is None else {"layer": layer}
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width,
           fill=tint(fill, k) if fill else None, **kw)


def hatch(c, x0, y0, x1, y1, color=MANY, step=0.16, width=0.5):
    """Oblique lines in a rectangle: the sign for "many ways" next to its colour."""
    h, x = y1 - y0, x0 - (y1 - y0) + step / 2
    while x < x1:
        a, b = max(x, x0), min(x + h, x1)
        if b - a > 0.02:
            c.segment((a, y0 + a - x), (b, y0 + b - x), color=color, width=width, layer=FILL)
        x += step


def many_bar(c, x0, y0, x1, y1, won=True, step=0.16):
    """A bar for a number of ways. won gives it the oblique lines, else it is nearly white."""
    rect(c, x0, y0, x1, y1, color=MANY, fill=MANY, k=0.72 if won else 0.93, width=0.7, layer=FILL)
    if won:
        hatch(c, x0, y0, x1, y1, step=step)


def named(c, x, y, s, r=0.19, color=WAY):
    """A thing with its name: a light disc with a letter or a digit."""
    c.circle((x, y), r, color=color, width=0.8, fill=tint(color, 0.85), layer=MARK)
    c.text((x, y), s, pos="center", color=color, size=SMALL, tick=True)


def atoms(seed, n, x0, y0, x1, y1, r=0.11, apart=2.6):
    """n places in a box at random, with a fixed seed, and no two of them closer than apart times the radius."""
    rnd, out = random.Random(seed), []
    for _ in range(200000):
        p = (rnd.uniform(x0 + 1.3 * r, x1 - 1.3 * r), rnd.uniform(y0 + 1.3 * r, y1 - 1.3 * r))
        if all(math.dist(p, q) > apart * r for q in out):
            out.append(p)
            if len(out) == n:
                return out
    raise AssertionError("no room for the atoms")


__all__ = ["BACK", "Counter", "ENERGY", "FACTOR", "FILL", "FULL", "GREY", "MANY", "MARK", "MEASURED", "ODD", "SMALL", "STORE",
           "WAY", "WIDE", "atoms", "bead", "box", "chance", "comb", "dice_sums", "exp", "factorial", "hatch", "lgamma", "ln_ways",
           "log", "many_bar", "math", "measured", "named", "page", "pl", "random", "rect", "shares_sum", "sqrt", "square", "tint",
           "ways", "words"]
