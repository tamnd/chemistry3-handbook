"""M1, Chapter 5, fig:flr-on-a-log-axis-like-sec. The three hills of the mass on an axis of factors of ten."""

import math

from _m1_05 import CASES, dot, graph, page, share, words

from chb.figlib import FULL, figure


@figure("m1-05-on-a-log-axis-like-sec", size=(FULL, 2.9), kind="graph",
        alt="The mass for each factor of ten in length, in percent, against the length from 1 to 10,000 units in factors of ten. Three hills of nearly the same shape and height stand side by side, with tops at 19, 99 and 399 units.")
def column(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 4), (0, 150), (1.2, 1.25, 12.6, 6.45), range(5), range(0, 151, 50), "length, units", "mass for each factor of ten, percent", xl=["1", "10", "100", "1000", "10{,}000"])
    for (p, colour, dash), word in zip(CASES, (r"90 \%", r"98 \%", r"99.5 \%"), strict=True):
        def height(u, p=p):
            return 100 * math.log(10) * 10 ** u * share(p, 10 ** u)
        f.curve(height, color=colour, dash=dash, width=1.8, n=500)
        top = -2 / math.log(p)
        assert abs(top - (2 / (1 - p) - 1)) < 0.05
        dot(c, f(math.log10(top), height(math.log10(top))), colour=colour, r=0.09)
        words(c, f(math.log10(top), 0)[0], f(0, height(math.log10(top)))[1] + 0.35, word, colour)
