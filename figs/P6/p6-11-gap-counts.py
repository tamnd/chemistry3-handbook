"""P6, Chapter 11, fig:rdf-gap-counts. The ways for each step from the first rod to the second."""

from _p6_11 import MANY, NARROW, THREE, graph, hatch, line_with_rods, page, rect, words

from chb.figlib import figure


@figure("p6-11-gap-counts", size=(NARROW, 2.5), kind="graph",
        alt="Five columns for the steps 2 to 6 with the heights 15, 10, 6, 3 and 1. Beside the first and the last column a "
            "small line with rods shows an example.")
def fig(c):
    page(c, NARROW, 2.5)
    f = graph(c, (1.3, 1.35, 7.3, 5.3), (1.4, 6.6), (0, 16), (2, 3, 4, 5, 6), (0, 5, 10, 15), "step from the first rod to the second / places", "ways")
    for s in range(2, 7):
        n = sum(w[1] - w[0] == s for w in THREE)
        (x0, y0), (x1, y1) = f(s - 0.32, 0), f(s + 0.32, n)
        rect(c, x0, y0, x1, y1, color=MANY, fill=MANY, k=0.7, width=0.9)
        hatch(c, x0, y0, x1, y1)
        words(c, (x0 + x1) / 2, y1 + 0.25, str(n))
    line_with_rods(c, 8.0, 4.5, 0.36, 10, (1, 3, 7))
    words(c, 9.8, 5.2, "step 2")
    line_with_rods(c, 8.0, 2.4, 0.36, 10, (1, 7, 9))
    words(c, 9.8, 3.1, "step 6")
