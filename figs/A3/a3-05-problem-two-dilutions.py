"""A3, Chapter 5, fig:glw-problem-dilutions. The quinine in one drink from two dilutions, with one straight line, a model."""

from _a3_05 import GLOW, NARROW, absorbance, ball, graph, log, page, whole, words

from chb.figlib import figure


@figure("a3-05-problem-two-dilutions", size=(NARROW, 2.7), kind="graph",
        alt="A graph with two points. The upright axis is the quinine computed for the drink, from 40 to 70 milligrams in a "
            "litre. At a dilution of 5 the point lies at 51.2, at a dilution of 25 it lies at 61.9.")
def fig(c):
    page(c, NARROW, 2.7)
    f = graph(c, (1.6, 1.35, 8.6, 6.0), (0, 30), (40, 70), (5, 25), (40, 50, 60, 70), "how many times thinner", "quinine computed for the drink / (mg/L)")
    for n, name in ((5, "51.2"), (25, "61.9")):
        a = absorbance(65 / n)
        v = 65 * whole(a) / (log(10) * a)
        assert f"{v:.1f}" == name
        p = f(n, v)
        ball(c, *p, 0.13)
        words(c, p[0] + 0.3, p[1] + 0.05, name, pos="right", color=GLOW)
    words(c, 9.0, 1.9, "a model", pos="right", color="mutedtext")
