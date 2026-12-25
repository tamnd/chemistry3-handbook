"""B2, Chapter 13, check control."""

from _b2_13 import DOWN, GREY, UP, curve, dot, graph, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("b2-13-check-control", size=(FULL, H), kind="graph",
        alt="Three curves of the flux against the amount of one enzyme, all through the point 1, 1. Curve p rises steeply to 2.8, curve q rises a little to 1.2, and line r is flat.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 5), (0, 3), (1.3, 1.3, 11.8, 5.6), range(6), (0, 0.5, 1, 1.5, 2, 2.5, 3), "amount of the enzyme, times the start", "flux, times the start", down=0.9)
    for s, ink, name in ((0.8, DOWN, "p"), (0.2, UP, "q"), (0.0, GREY, "r")):
        def g(x, s=s):
            return 1 / (1 - s + s / x) if s else 1.0
        curve(c, f, g, 0.02, 5, ink, width=2.0)
        words(c, 12.1, f(5, g(5))[1] + {"p": 0, "q": 0.1, "r": -0.12}[name], name, ink, pos="right")
    dot(c, f(1, 1), "ink", 0.12)
    words(c, f(1.1, 0)[0], f(0, 0.72)[1], "now", pos="right")
