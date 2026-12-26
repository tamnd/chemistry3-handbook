"""M1, Chapter 5, fig:flr-answer-find-p. The line of the problem with a step of a factor of ten."""

import math

from _m1_05 import ONE, TWO, dot, graph, num, page, words

from chb.figlib import FULL, figure


@figure("m1-05-answer-find-p", size=(FULL, 2.9), kind="graph",
        alt="The line of the problem. Two dots stand on it, at 4 percent and one unit, and at 0.4 percent and 57 units. A step of 56 units to the right and a factor of ten down joins them.")
def answer(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 140), (-2, 1), (1.5, 1.25, 12.6, 6.45), range(0, 141, 10), range(-2, 2), "length, units", "share of the chains, percent", yl=["0.01", "0.1", "1", "10"])
    step = -1 / math.log10(0.96)
    assert round(step) == 56
    a, b = (1, math.log10(4)), (1 + step, math.log10(0.4))
    assert abs(math.log10(100 * num(0.96, b[0])) - b[1]) < 1e-9
    c.path([f(x, math.log10(100 * num(0.96, x))) for x in (1, 140)], color=ONE, width=1.9)
    c.path([f(*a), f(b[0], a[1]), f(*b)], color=TWO, width=1.2, dash="dashed")
    for q in (a, b):
        dot(c, f(*q), colour=TWO, r=0.1)
    words(c, *f(29, 0.78), "56 units", colour=TWO)
    words(c, *f(60, 0.2), "ten times smaller", pos="right", colour=TWO)
