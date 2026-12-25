"""M1, Chapter 11, fig:tac-two-models. The nine samples of Barranco-Garcia and others 2023 between the lines of the two laws, computed. Right: the whole range, with the piece of the left graph marked."""

import math

from _m1_11 import ONE, THREE, TRIADS, TWO, WRONG, graph, mark, page, words
from chb.figlib import FULL, figure


@figure("m1-11-test-of-two-models", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Left: a graph with the share of mm to the right and the share of mr upwards. A straight line for the site and a curve above it for the end of the chain. The nine points lie close to the line. Right: a small graph with the whole range from 0 to 1.")
def test_of_two_models(c):
    page(c, FULL, 3.3)
    f = graph(c, (0.8, 1.0), (0, 0.2), (1.5, 1.6, 8.0, 7.3), [0.8, 0.85, 0.9, 0.95, 1.0], [0, 0.05, 0.1, 0.15, 0.2], "share of $mm$", "share of $mr$")
    g = graph(c, (0, 1), (0, 0.6), (9.6, 3.3, 13.0, 6.6), [0, 1], [0, 0.5], "$mm$", "$mr$", down=0.75)
    for h, a, b in ((f, 0.8, 1.0), (g, 0.0, 1.0)):
        grid = [a + (b - a) * k / 60 for k in range(61)]
        c.path([h(x, 2 * (1 - x) / 3) for x in grid if x >= 0.25], color=ONE, width=1.8)
        c.path([h(x, 2 * (math.sqrt(x) - x)) for x in grid], color=TWO, width=1.8, dash="dashed")
    for r in TRIADS:
        mark(c, f(r["mm"] / 100, r["mr"] / 100), "circle", THREE)
    c.path([g(0.8, 0), g(1, 0), g(1, 0.2), g(0.8, 0.2)], closed=True, color=WRONG, width=1.2)
    words(c, *f(0.853, 0.171), "the end decides", colour=TWO, pos="right")
    words(c, *f(0.806, 0.05), "the site decides", colour=ONE, pos="right")
    mark(c, (9.75, 1.55), "circle", THREE)
    words(c, 10.05, 1.55, "nine samples, measured", pos="right")
