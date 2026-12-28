"""T2, Chapter 7, fig:hxr-largest-wins. The overall coefficient against the better film for three worse films."""

from _t2_07 import COLD, FULL, HEAT, STILL, figure, graph, page, says, whole, words

import math


@figure("t2-07-largest-wins", size=(FULL, 3.2), kind="graph",
        alt="A graph with two axes in powers of ten. Three curves of U against the better film from 100 to 10,000. With a worse film of 50 the curve is flat below 50. "
            "With 500 it bends and goes to about 450. With 5000 it still climbs at the right end, to 2700.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.7, 1.6, 9.4, 6.9), (2, 4), (1, 4), [2, 3, 4], [1, 2, 3, 4], "coefficient of the better film", "U in W/(m² K)",
              xticklabels=["100", "1000", "10{,}000"], yticklabels=["10", "100", "1000", "10{,}000"])
    for bad, ink, word in ((5000, HEAT, "5000"), (500, STILL, "500"), (50, COLD, "50")):
        f = lambda e, b=bad: math.log10(whole(10**e, b))            # noqa: E731
        c.path([g(2 + 2 * i / 80, f(2 + 2 * i / 80)) for i in range(81)], color=ink, width=2.3)
        words(c, 9.65, g(4, f(4))[1], word, pos="right", colour=ink)
    words(c, 10.9, 6.75, ["coefficient of the", "worse film:"], colour="mutedtext")
    says(c, 13.2, 0.25, "computed with 1 mm of steel")
