"""P6, Chapter 14, fig:top-read-the-top. Three invented reactions with the same slope and the count for balls."""

from _p6_14 import curve, ENERGY, FULL, graph, GREY, MANY, page, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-check-read-the-top", size=(FULL, 2.7), kind="graph",
        alt="Four parallel falling lines, logarithm of the rate constant against 1/T. From top to bottom: X, the dashed line of "
        "balls, Y a little below it, Z far below.")
def f(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.2, 1.2, 11.4, 5.9), (0, 10), (0, 10), [], [], "$1/T$", "$\\ln k_\\mathrm{r}$")
    for name, top, color, dash in (("X", 9.3, WAY, None), ("balls", 8.0, GREY, "dashed"), ("Y", 7.2, MANY, None), ("Z", 4.6, ENERGY, None)):
        curve(c, g, lambda x, top=top: top - 0.42 * x, 0, 10, color, width=2.0, dash=dash)
        words(c, 11.6, g(0, top - 4.2)[1], name, pos="right", color=color)
    words(c, *g(9.8, 9.3), "invented", pos="left", size=SMALL, color=GREY)
