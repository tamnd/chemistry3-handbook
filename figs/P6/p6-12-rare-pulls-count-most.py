"""P6, Chapter 12, fig:ups-rare. A bell of work with a spread of 3 kT, and the same bell times the factor."""

from _p6_12 import ENERGY, FACTOR, FULL, SMALL, WAY, arrow, bell, curve, graph, page, under, words

from chb.figlib import figure


@figure("p6-12-rare-pulls-count-most", size=(FULL, 2.8), kind="graph",
        alt="Two bells of the same shape and height over the work minus the free energy, from -14 to 14 kT. The bell of the tries has "
        "its middle at +4.5, the bell with the factor at -4.5. A line stands at 0, halfway between. Only a small part of the "
        "tries lies under the second bell.")
def f(c):
    page(c, FULL, 2.8)
    s = 3
    g = graph(c, (1.0, 1.35, 13.0, 5.6), (-15, 15), (0, 1.22), range(-12, 13, 4), [], "work minus $\\Delta A$, in $kT$", "")
    under(c, g, lambda w: bell(w, 4.5, s), -15, -4.5, ENERGY, k=0.2)
    under(c, g, lambda w: bell(w, -4.5, s), -14.9, 6, FACTOR, k=0.9)
    curve(c, g, lambda w: bell(w, 4.5, s), -15, 15, WAY, width=2.0)
    curve(c, g, lambda w: bell(w, -4.5, s), -15, 15, FACTOR, width=2.0, dash="dashed")
    c.segment(g(0, 0), g(0, 1.18), width=1.3)
    words(c, *g(0, 1.26), "$\\Delta A$")
    words(c, *g(4.5, 1.08), "how often a try comes", pos="right", color=WAY)
    words(c, *g(-4.5, 1.08), "how much it counts", pos="left", color=FACTOR)
    for m, color in ((4.5, WAY), (-4.5, FACTOR)):
        c.segment(g(m, 0), g(m, 1), color=color, width=0.8, dash="dotted")
    y = g(0, 0.5)[1]
    arrow(c, g(0, 0.5), (g(4.5, 0)[0], y), color=WAY)
    arrow(c, g(0, 0.5), (g(-4.5, 0)[0], y), color=FACTOR)
    words(c, *g(2.25, 0.58), "4.5", size=SMALL, color=WAY)
    words(c, *g(-2.25, 0.58), "4.5", size=SMALL, color=FACTOR)
