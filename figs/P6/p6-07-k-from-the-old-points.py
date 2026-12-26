"""P6, Chapter 7, fig:keq-old-points. The measured constants of the exchange of hydrogen."""

from _p6_07 import FULL, GREY, POINTS, dots, graph, page, words

from chb.figlib import figure


@figure("p6-07-k-from-the-old-points", size=(FULL, 2.7), kind="graph",
        alt="Temperature from 0 to 800 kelvin, constant K from 1.5 to 4.5. Seventeen points: two near 83 kelvin at 2.2 to 2.4, three near 194 "
            "at 2.8 to 3.0, four near 272 to 297 at 3.2 to 3.3, two near 383 at 3.5, two near 542 at 3.8, and four between 670 and 742 "
            "from 3.35 to 4.2. A broken line lies at 4.")
def f(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.5, 1.35, 12.9, 5.95), (0, 800), (1.5, 4.5), [0, 200, 400, 600, 800], [2, 3, 4], "$T$ / K", "$K$")
    c.segment(g(0, 4), g(800, 4), color=GREY, width=1.0, dash="dashed")
    words(c, *g(20, 4.18), "the cards", pos="right", color=GREY)
    dots(c, g, POINTS)
    words(c, *g(110, 2.2), "measured", pos="right")
