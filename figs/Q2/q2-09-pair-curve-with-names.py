"""Q2, Chapter 9, fig:spr-pair. The pair curve of argon with its two numbers."""

from _q2_09 import EPSILON, EXACT, FULL, GREY, HYBRID, MARK, SIGMA, arrow, graph, page, pair, through, words

from chb.figlib import figure


@figure("q2-09-pair-curve-with-names", size=(FULL, 2.7), kind="graph",
        alt="The energy of two atoms of argon against their distance from 0.3 to 0.8 nanometre. The curve falls steeply through zero at "
            "0.349 nanometre, which is the size, and has its lowest point at 0.391 nanometre and minus 0.98 kilojoule per mole, which is the "
            "depth. At the left the atoms push, at the right they pull. At 0.8 the curve is nearly zero.")
def fig(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.2, 1.3, 12.6, 5.9), (0.3, 0.8), (-1.2, 1.6), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8), (-1, 0, 1), "distance $r$ / nm", "energy of the pair / (kJ/mol)", xat=-1.2)
    c.segment(f(0.3, 0), f(0.8, 0), color=GREY, width=0.7)
    low = 2 ** (1 / 6) * SIGMA
    assert (round(low, 3), round(pair(low), 2)) == (0.391, -0.98)
    through(c, f, [(0.3 + 0.001 * i, pair(0.3 + 0.001 * i)) for i in range(501)], width=2.0)
    c.circle(f(SIGMA, 0), 0.09, color=HYBRID, width=0.6, fill=HYBRID, layer=MARK)
    c.segment(f(SIGMA + 0.003, 0.04), f(0.368, 0.42), color=HYBRID, width=0.7)
    words(c, f(0.37, 0)[0], f(0, 0.45)[1], "zero at the size $\\sigma$ = 0.349 nm", pos="right", color=HYBRID)
    arrow(c, f(low, 0), f(low, -EPSILON), both=True, color=EXACT)
    words(c, f(low, 0)[0] + 0.15, f(0, -0.38)[1], "depth $\\varepsilon$", pos="right", color=EXACT)
    words(c, f(0.37, 0)[0], f(0, 1.25)[1], "steep: the atoms push", pos="right")
    words(c, f(0.5, 0)[0], f(0, -0.62)[1], "gentle: the atoms pull", pos="right")
