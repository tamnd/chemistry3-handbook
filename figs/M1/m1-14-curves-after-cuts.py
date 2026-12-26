"""M1, Chapter 14: the mass curve of Flory after 0, 1, 3 and 10 cuts."""

import math

from _m1_14 import ONE, RADICAL, TWO, graph, hill, page, says, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-curves-after-cuts", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four hills of the same shape on a logarithmic axis of the molar mass, in units of the first number average. The hill without "
             "cuts has its top at 2, after one cut at 1, after three cuts at one half, after ten cuts near 0.18.")
def curves(c):
    page(c, FULL, H)
    f = graph(c, (-2, 1.3), (0, 0.72), (0.9, 1.25, 13.0, 5.3), (-2, -1, 0, 1), (), "molar mass, first $M_\\mathrm{n}$ = 1", "mass", xl=("0.01", "0.1", "1", "10"))
    for q, ink in ((0, "ink"), (1, ONE), (3, TWO), (10, RADICAL)):
        b = 1 + q
        c.path([f(-2 + 0.02 * k, hill(10 ** (-2 + 0.02 * k), b)) for k in range(166)], color=ink, width=1.8)
        words(c, *f(math.log10(2 / b), 0.6), ("no cut", "1 cut", "3 cuts", "10 cuts")[(0, 1, 3, 10).index(q)], ink)
    says(c, 13.0, 0.3, "computed")
