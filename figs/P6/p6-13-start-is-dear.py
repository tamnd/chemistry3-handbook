"""P6, Chapter 13, fig:nei-start-dear. The weight of one wound piece against its length."""

from _p6_13 import (
    ENERGY,
    FACTOR,
    FULL,
    MARK,
    SMALL,
    STORE,
    decades,
    graph,
    log10,
    page,
    words,
)
from chb.figlib import figure


@figure("p6-13-start-is-dear", size=(FULL, 2.8), kind="graph",
        alt="Number of wound links from 0 to 30, weight from 0.001 to 100 in powers of ten. At 0 links the weight is 1. With the "
            "first link it falls to 0.0014, and then it rises on a straight line of dots and passes 1 at 21 links.")
def f(c):
    page(c, FULL, 2.8)
    at, names = decades(-3, 1)
    g = graph(c, (1.9, 1.3, 12.8, 6.2), (-0.5, 30.5), (-3.2, 1.7), [0, 5, 10, 15, 20, 25, 30], at, "wound links in the piece", "weight", yticklabels=names)
    c.segment(g(-0.5, 0), g(30.5, 0), color=STORE, width=1.0, dash="dashed")
    w = [1.0] + [1e-3 * 1.4**j for j in range(1, 31)]
    c.path([g(j, log10(v)) for j, v in enumerate(w)][1:], color=FACTOR, width=1.0)
    c.segment(g(0, 0), g(1, log10(w[1])), color=ENERGY, width=1.6, arrow="->")
    for j, v in enumerate(w):
        c.circle(g(j, log10(v)), 0.085, color=FACTOR, fill=FACTOR, width=0.4, layer=MARK)
    words(c, *g(1.2, -1.2), "the dear start", pos="right", color=ENERGY)
    words(c, *g(13, -1.75), "each link pays 1.4", pos="right", color=FACTOR)
    words(c, *g(21, 0.42), "21 links", pos="left")
    words(c, *g(8, 0.25), "loose thread: 1", color=STORE, size=SMALL)
    assert w[20] < 1 < w[21]
