"""M1, Chapter 7: check slower or shorter."""

import math

from _m1_07 import GREY, ONE, TWO, graph, page, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-check-slower-or-shorter", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left: conversion against time. The curve of flask P lies on the grey one. The curve of flask Q starts late and is then parallel to the grey one. "
            "Right: the shares of the lengths. The hump of P lies at smaller lengths than the grey hump.")
def slower_check(c):
    page(c, FULL, H)
    f = graph(c, (0, 8), (0, 80), (1.35, 1.15, 6.35, 4.85), (0, 2, 4, 6, 8), (0, 40, 80), "time in hours", "conversion in percent")
    g = graph(c, (0, 10), (0, 1.1), (8.2, 1.15, 13.2, 4.85), (0, 2, 4, 6, 8, 10), (), "length in thousands of units", "share of the mass")
    law = lambda t: 100 * (1 - math.exp(-0.15 * t))
    f.curve(law, 0, 8, color=GREY, width=4.0)
    f.curve(law, 0, 8, color=ONE, width=1.4, dash="dashed")
    f.curve(lambda t: law(max(0, t - 2)), 0, 8, color=TWO, width=1.8, dash="dotted", n=160)
    words(c, *f(4.4, 57), "P", ONE)
    words(c, *f(5.6, 34), "Q", TWO)
    for m, ink, dash, w in ((2.4, GREY, "solid", 3.0), (0.8, ONE, "dashed", 1.6)):
        g.curve(lambda x, m=m: (x / m) * math.exp(1 - x / m), 0, 10, color=ink, width=w, dash=dash, n=160)
    words(c, *g(2.6, 0.56), "P", ONE)
    words(c, *g(4.1, 0.98), "nothing added", GREY, "right")
