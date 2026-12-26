"""M1, Chapter 4, fig:stg-price-of-a-slip. The mean length against the free ends of the scarce sort for five balances."""

import math

from _m1_04 import GREY, graph, length, page, words

from chb.figlib import FULL, figure

BALANCES = [(1.0, "ink", "solid"), (0.999, "series1", "solid"), (0.99, "series2", "dashed"), (0.98, "series3", "solid"), (0.95, "series4", "dashed")]


@figure("m1-04-price-of-a-slip", size=(FULL, 3.4), kind="graph",
        alt="The mean length from 1 to 10,000 units against the free scarce ends from 100 percent on the left to 0.01 percent on the right, both in factors of ten. For equal numbers the graph is a straight line. "
            "Four curves follow it and then go flat: at 39 units for the balance 0.95, at 99 for 0.98, at 199 for 0.99 and near 2000 for 0.999.")
def slips(c):
    page(c, FULL, 3.4)
    f = graph(c, (0, 4), (0, 4), (1.6, 1.25, 11.0, 7.75), range(5), range(5), "free ends of the scarce sort, percent", "mean length, units",
              xl=["100", "10", "1", "0.1", "0.01"], yl=["1", "10", "100", "1000", "10{,}000"])
    for s, colour, dash in BALANCES:
        f.curve(lambda u, s=s: math.log10(length(1 - 10 ** -u, s)), color=colour, dash=dash, width=1.8)
        at = f(4, math.log10(length(1 - 1e-4, s)))
        words(c, *at, "equal" if s == 1 else f"{s:g}", pos="right", gap=8, colour=colour)
    assert [round(length(1.0, s)) for s in (0.999, 0.99, 0.98, 0.95)] == [1999, 199, 99, 39]
    words(c, 11.4, 8.25, "balance", colour=GREY, pos="right")
