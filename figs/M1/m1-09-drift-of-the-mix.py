"""M1, Chapter 9, fig:cop-drift-of-the-mix. The model pair from equal amounts: mixture, new chains, all chains."""

from _m1_09 import GREY, MODEL, ONE, THREE, TWO, dot, drift, graph, page, words
from chb.figlib import FULL, figure


@figure("m1-09-drift-of-the-mix", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Against the conversion from nothing to all: the share of A in the mixture falls from one half to nothing, the share of A in the chains that form now falls from 0.8, and the share in all chains together falls slowly from 0.8 to one half.")
def drift_of_the_mix(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 1), (0, 1), (1.4, 1.25, 8.6, 6.75), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 0.25, 0.5, 0.75, 1], "conversion", "share of A", yl=["0", "", "0.5", "", "1"])
    rows = drift(0.5, *MODEL, [k / 100 for k in range(100)])
    for k, colour, dash in ((1, GREY, "dashed"), (2, ONE, "solid"), (3, TWO, "dashdotted")):
        c.path([f(r[0], r[k]) for r in rows], color=colour, width=1.9, dash=dash)
    here = drift(0.5, *MODEL, [0.6])[0]
    c.segment(f(0.6, 0), f(0.6, 1), color=THREE, width=1.0, dash="dotted")
    for k, colour in ((1, GREY), (2, ONE), (3, TWO)):
        dot(c, f(0.6, here[k]), colour=colour)
    words(c, 8.95, f(0, 0.555)[1], "all chains so far", pos="right", colour=TWO)
    words(c, 8.95, f(0, 0.26)[1], "the chains that form now", pos="right", colour=ONE)
    c.segment((8.9, f(0, 0.25)[1]), f(0.83, 0.13), color=ONE, width=0.7)
    words(c, 8.95, f(0, 0.09)[1], "the mixture that is left", pos="right", colour=GREY)
    c.segment((8.9, f(0, 0.08)[1]), f(0.92, 0.01), color=GREY, width=0.7)
