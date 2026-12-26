"""P6, Chapter 11, fig:rdf-thin-gas. g(r) of a thin gas and the factor of the pair."""

from _p6_11 import ENERGY, MARK, MODEL, NARROW, WAY, exp, graph, one, page, smooth_energy, words

from chb.figlib import figure


@figure("p6-11-thin-gas-gives-the-pair", size=(NARROW, 2.5), kind="graph",
        alt="Dots and a line against the distance from 0.2 to 1.2 nanometres. Both are zero up to 0.31, rise steeply to a "
            "peak near 2.2 at 0.39, and fall to one without a second hill. The dots lie close to the line.")
def fig(c):
    page(c, NARROW, 2.5)
    f = graph(c, (1.1, 1.3, 9.3, 5.4), (0.2, 1.2), (0, 2.6), (0.2, 0.4, 0.6, 0.8, 1.0, 1.2), (0, 1, 2), "distance $r$ / nm", "$g(r)$")
    one(c, f, "")
    f.curve(lambda x: exp(-smooth_energy(x) / 150), 0.25, 1.2, color=ENERGY, width=1.6, n=300)
    for x, v in MODEL["gas"][::2]:
        if 0.3 < x < 1.2:
            c.circle(f(x, v), 0.06, color=WAY, width=0.6, fill=WAY, layer=MARK)
    c.circle((6.0, 4.9), 0.07, color=WAY, fill=WAY, layer=MARK)
    words(c, 6.3, 4.9, "the gas, simulated", pos="right")
    c.segment((5.7, 4.35), (6.15, 4.35), color=ENERGY, width=1.6)
    words(c, 6.3, 4.35, "the factor of the pair", pos="right")
