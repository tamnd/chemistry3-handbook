"""M1, Chapter 7: transfer cuts the length."""

from _m1_07 import ONE, RADICAL, THREE, dot, graph, lines, page, words

from chb.figlib import FULL, figure


H = 2.3


@figure("m1-07-transfer-cuts-the-length", size=(FULL, H), aspect="auto", kind="graph",
        alt="One over the mean length against the ratio of T to monomer. Three straight lines leave the height 0.002 and climb with the slopes 0.1, 0.5 and 2.")
def mayo(c):
    page(c, FULL, H)
    f = graph(c, (0, 0.01), (0, 0.0125), (1.75, 1.15, 8.9, 5.1), (0, 0.002, 0.004, 0.006, 0.008, 0.01), (0, 0.004, 0.008, 0.012), r"$[\mathrm{T}]/[\mathrm{M}]$", r"$1/X_\mathrm{n}$")
    for C, ink, dash, end in ((2, RADICAL, "solid", 0.0051), (0.5, ONE, "dashed", 0.0098), (0.1, THREE, "dotted", 0.0098)):
        c.path([f(0, 0.002), f(end, 0.002 + C * end)], color=ink, width=1.8, dash=dash)
    words(c, *f(0.0053, 0.0118), "$C = 2$", RADICAL, "right")
    words(c, 9.2, f(0, 0.0069)[1], "$C = 0.5$", ONE, "right")
    words(c, 9.2, f(0, 0.003)[1], "$C = 0.1$", THREE, "right")
    dot(c, f(0, 0.002), "circle", "ink")
    lines(c, 9.2, 1.5, ("Without T: 500 units",), "mutedtext", "right")
