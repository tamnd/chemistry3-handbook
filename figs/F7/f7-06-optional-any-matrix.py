"""F7, Chapter 6, fig:chr-any-matrix. Free numbers and their mean over the six moves."""

import numpy as np
from _f7 import RIGHT, page
from _f7_05 import matrix
from _f7_06 import ROWS, SIX, TWO, row, tint

from chb.figlib import FULL, figure


def mean(first, second, free):
    """The mean over the six moves of second(R) free first(R) back."""
    return sum(second(n) @ free @ np.linalg.inv(first(n)) for n in SIX) / 6


@figure("f7-06-optional-any-matrix", size=(FULL, 2.2), kind="drawing",
        alt="Two lines. In the first a matrix with one row, 5 and 3, goes over the mean of six moves into 0 and 0. It stands between the pair E and the row A1. In the second a matrix with 5, 1, 2, 3 goes into 4, 0, 0, 4. It stands between the pair E and itself.")
def free(c):
    page(c, FULL, 2.2)

    def pair(n):
        return TWO[n]

    def ones(_):
        return np.array([[1.0]])

    cases = ((np.array([[5.0, 3.0]]), ones, r"\text{from}\ " + row("E") + r"\ \text{to}\ " + row("A1"), 4.25),
             (np.array([[5.0, 1.0], [2.0, 3.0]]), pair, r"\text{from}\ " + row("E") + r"\ \text{to}\ " + row("E"), 1.75))
    assert ROWS["C3v"]["E"][0] == 2
    c.label((5.0, 5.1), r"\mathsf{X}", pos="center")
    c.label((11.2, 5.1), r"\mathsf{M}", pos="center", color=RIGHT)
    for x, second, words, y in cases:
        m = mean(pair, second, x)
        want = np.zeros((1, 2)) if len(x) == 1 else np.trace(x) / 2 * np.eye(2)
        assert np.allclose(m, want, atol=1e-6)
        c.label((1.6, y), words, pos="center")
        matrix(c, (5.0, y), x, cell=(0.95, 0.75), digits=0)
        c.arrow((6.7, y), (9.4, y), width=1.6)
        c.text((8.05, y + 0.35), "mean over", size="small")
        c.text((8.05, y - 0.35), "six moves", size="small")
        matrix(c, (11.2, y), np.round(want, 6), cell=(0.95, 0.75), digits=0, shade=(lambda i, j: tint(RIGHT, 0.8) if i == j else None) if len(x) == 2 else None)
    c.label((11.2, 0.4), r"4 = \tfrac12(5 + 3)", pos="center", size="small")
    c.label((11.2, 3.35), r"\text{nothing is left}", pos="center", size="small")
