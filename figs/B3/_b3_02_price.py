"""The line of the share of errors against the price of a wrong pair at 37 degrees C, shared by two figures of B3 Chapter 2."""

import math

from _b3 import DNA
from _b3_01 import plot
from _b3_numbers import BODY, R

RT = R * BODY


def share(price):
    return 1 / (1 + math.exp(price / RT))


def frame(c, y, high, xs, decades, xticks):
    """The graph from (1.6, y) with the share on a logarithmic axis down to 10 to the power -decades."""
    marks = list(range(0, -decades - 1, -1 if decades < 6 else -2))
    at = plot(c, 1.6, y, 11.5, high, xs, (-decades, 0), xticks, marks, "", "share of errors", ywords=["1" if k == 0 else f"$10^{{{k}}}$" for k in marks])
    n = 200
    line = [(xs[1] * k / n, math.log10(share(xs[1] * k / n))) for k in range(n + 1)]
    c.path([at(*p) for p in line if p[1] >= -decades], color=DNA, width=2.2)
    return at


__all__ = ["RT", "frame", "share"]
