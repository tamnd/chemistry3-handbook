"""P6, Chapter 11, fig:rdf-order-fades. g(r) of the three counted models of argon."""

from _p6_11 import FACTOR, FULL, MANY, MODEL, WAY, graph, one, page, through, words

from chb.figlib import figure


@figure("p6-11-order-that-fades", size=(FULL, 3.3), kind="graph",
        alt="Three curves one over the other, against the distance from 0 to 1.3 nanometres. The top one, of the crystal, has "
            "high narrow peaks up to the right edge. The middle one, of the liquid, has a peak, a valley and two weaker "
            "hills. The lowest one, of the gas, has one low hill near 0.4 and is one after it.")
def fig(c):
    page(c, FULL, 3.3)
    for y0, state, name, top_, h, color in ((5.35, "crystal", "crystal, 50 K", 6, 2.6, MANY), (2.95, "liquid-100", "liquid, 100 K", 3, 1.9, FACTOR), (1.3, "gas", "gas, 150 K", 3, 1.4, WAY)):
        f = graph(c, (1.1, y0, 10.4, y0 + h), (0, 1.3), (0, top_), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2) if y0 < 2 else (), (0, 1, 3, 5) if top_ == 6 else (0, 1, 2), "distance $r$ / nm" if y0 < 2 else "", "$g(r)$" if y0 > 5 else "")
        through(c, f, MODEL[state], color=color, width=1.6, most=top_)
        one(c, f, "")
        words(c, 10.65, y0 + 0.75, name, pos="right", color=color)
