"""M1, Chapter 5, fig:flr-check-what-happened. A narrow sample, a Flory crowd and a mixture on the axis of a gel column."""

import math

from _m1_05 import CASES, graph, page, per_decade, words

from chb.figlib import FULL, figure


@figure("m1-05-check-what-happened", size=(FULL, 3.0), kind="graph",
        alt="The mass for each factor of ten in percent against the length from 1 to 10,000 units, in factors of ten. K is a high, narrow hill at 100 units. L is a hill of 125 percent with its top at 200 units. M has two low hills, with tops near 60 and near 2000 units.")
def happened(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 4), (0, 300), (1.2, 1.25, 12.6, 6.7), range(5), range(0, 301, 50), "length, units", "mass for each factor of ten, percent", xl=["1", "10", "100", "1000", "10{,}000"])
    s = math.sqrt(math.log(1.12)) / math.log(10)
    curves = [("K", lambda u: 100 / (s * math.sqrt(2 * math.pi)) * math.exp(-((u - 2) ** 2) / (2 * s * s)), 1.72, 245), ("L", lambda u: per_decade(100, 10 ** u), 2.62, 115),
              ("M", lambda u: 0.5 * per_decade(30, 10 ** u) + 0.5 * per_decade(1000, 10 ** u), 3.62, 62)]
    for (name, law, x, y), (_, colour, dash) in zip(curves, CASES, strict=True):
        f.curve(law, color=colour, dash=dash, width=1.8, n=500)
        words(c, *f(x, y), name, colour=colour)
