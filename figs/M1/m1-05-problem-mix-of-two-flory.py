"""M1, Chapter 5, fig:flr-problem-mix-of-two-flory. Equal masses of two Flory crowds on the axis of a gel column."""

from _m1_05 import ONE, graph, page, per_decade

from chb.figlib import FULL, figure


@figure("m1-05-problem-mix-of-two-flory", size=(FULL, 2.8), kind="graph",
        alt="The mass for each factor of ten in percent against the length from 1 to 10,000 units, in factors of ten. One wide hill of 83 percent with its top near 130 units and a shoulder on its right side near 350 units.")
def mix(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 4), (0, 100), (1.2, 1.25, 12.6, 6.2), range(5), range(0, 101, 25), "length, units", "mass for each factor of ten, percent", xl=["1", "10", "100", "1000", "10{,}000"])
    f.curve(lambda u: 0.5 * per_decade(50, 10 ** u) + 0.5 * per_decade(200, 10 ** u), color=ONE, width=1.9, n=500)
