"""P6, Chapter 7, fig:keq-exponent. What an error of the floor does to the constant."""

from _p6_07 import ENERGY, FULL, GREY, MANY, R, SMALL, WAY, curve, exp, graph, page, words

from chb.figlib import figure


@figure("p6-07-error-in-the-exponent", size=(FULL, 2.7), kind="graph",
        alt="Temperature from 250 to 1500 kelvin, factor on K from 1 to 10. For an error of 5 kilojoule per mole the factor is 7.5 at 298 kelvin "
            "and 1.8 at 1000. For 2 it is 2.2 and 1.3. For 1 it is 1.5 and 1.1.")
def f(c):
    page(c, FULL, 2.7)

    def factor(e, t):
        return exp(1000 * e / (R * t))
    assert [f"{factor(e, t):.1f}" for e in (5, 2, 1) for t in (298.15, 1000)] == ["7.5", "1.8", "2.2", "1.3", "1.5", "1.1"]
    g = graph(c, (1.6, 1.35, 12.9, 5.9), (250, 1500), (1, 10), [250, 500, 750, 1000, 1250, 1500], [1, 2, 4, 6, 8, 10], "$T$ / K",
              "$K$ is wrong by this factor")
    for e, color, dash, at in ((5, ENERGY, None, (420, 4.6)), (2, MANY, "dashed", (430, 2.15)), (1, WAY, None, (285, 1.0))):
        curve(c, g, lambda t, e=e: factor(e, t), 262 if e == 5 else 250, 1500, color, dash=dash, width=1.8)
    words(c, *g(430, 4.9), "error of 5 kJ/mol", pos="right", color=ENERGY)
    words(c, *g(335, 2.75), "2 kJ/mol", pos="right", color=MANY)
    c.segment(g(1300, 1.12), g(1300, 2.2), color=GREY, width=0.5)
    words(c, *g(1300, 2.55), "1 kJ/mol", pos="center", color=WAY)
    c.segment(g(298.15, 1), g(298.15, 10), color=GREY, width=0.6, dash="dashed")
    words(c, *g(310, 9.4), "298 K", pos="right", size=SMALL, color=GREY)
