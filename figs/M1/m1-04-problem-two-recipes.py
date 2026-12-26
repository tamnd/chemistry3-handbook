"""M1, Chapter 4, fig:stg-problem-two-recipes. The mean length of two invented batches against time."""

import math

from _m1_04 import dot, graph, page, words

from chb.figlib import FULL, figure

TIMES = (0, 1, 2, 4, 6, 8, 10, 12, 16, 20, 24)
S, K = 0.96, 4.0


def straight(t):
    return 1 + 2.5 * t


def capped(t):
    """The scarce ends a and the others b, with b = 1 at the start: a second order with unequal numbers."""
    if t == 0:
        return 1.0
    r = S * math.exp(-K * (1 - S) * t)
    b = (1 - S) / (1 - r)
    return (1 + S) / (r * b + b)


@figure("m1-04-problem-two-recipes", size=(FULL, 3.2), kind="graph",
        alt="The mean length from 0 to 70 units against the time from 0 to 24 hours. The dots of G stand on a straight line from 1 to 61 units. The dots of H rise faster at first, cross the line near 17 hours and bend: 23 units at 6 hours, 37 at 12 "
            "and 47 at 24.")
def recipes(c):
    page(c, FULL, 3.2)
    f = graph(c, (0, 24), (0, 70), (1.3, 1.25, 12.2, 7.2), range(0, 25, 4), range(0, 71, 10), "time, h", "mean length, units")
    for name, g, colour, kind in (("G", straight, "series1", "circle"), ("H", capped, "series2", "square")):
        f.curve(g, color=colour, width=1.1, n=300)
        for t in TIMES:
            dot(c, f(t, g(t)), kind, colour, 0.1)
        words(c, *f(24, g(24)), name, colour, pos="right", gap=10)
    assert [round(capped(t)) for t in (6, 12, 24)] == [23, 37, 47]
