"""P6, Chapter 12, fig:ups-ways. The number of ways for each place of the end of ten links."""

from _p6_12 import FILL, FULL, GREY, MANY, SMALL, comb, graph, hatch, page, rect, words

from chb.figlib import figure


@figure("p6-12-ways-of-an-end", size=(FULL, 2.8), kind="graph",
        alt="Eleven bars over the places from -10 to +10 in steps of 2. The ways are 1, 10, 45, 120, 210, 252, 210, 120, 45, 10 and "
        "1.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.4, 1.35, 13.0, 6.0), (-11.2, 11.2), (0, 290), range(-10, 11, 2), (0, 100, 200), "place of the end, in links", "ways")
    for r in range(11):
        n, x = comb(10, r), 2 * r - 10
        (x0, y0), (x1, y1) = g(x - 0.8, 0), g(x + 0.8, n)
        rect(c, x0, y0, x1, y1, color=MANY, fill=MANY, k=0.7, layer=FILL)
        if n > 40:
            hatch(c, x0, y0, x1, y1)
        words(c, (x0 + x1) / 2, y1 + 0.24, f"{n}", color=MANY)
    words(c, *g(-10.9, 262), "together 1024 ways", pos="right", size=SMALL, color=GREY)
