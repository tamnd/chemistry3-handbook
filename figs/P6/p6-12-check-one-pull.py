"""P6, Chapter 12, fig:ups-check-pull. A page of a notebook with the work of eight tries."""

from _p6_12 import ENERGY, FACTOR, FULL, GREY, SMALL, graph, invented, mean, page, words

from chb.figlib import figure


@figure("p6-12-check-one-pull", size=(FULL, 2.7), kind="graph",
        alt="Eight open rings for the tries 1 to 8: 22.3, 21.1, 23.6, 20.7, 18.6, 22.9, 21.4 and 22.2 kT. A line at 20 kT. Only try 5 "
        "lies below it.")
def f(c):
    page(c, FULL, 2.7)
    w = (22.3, 21.1, 23.6, 20.7, 18.6, 22.9, 21.4, 22.2)
    assert f"{mean(w):.1f}" == "21.6"
    g = graph(c, (1.4, 1.35, 11.0, 5.9), (0.4, 8.6), (17, 25), range(1, 9), (18, 20, 22, 24), "try", "work in $kT$")
    c.segment(g(0.4, 20), g(8.6, 20), color=FACTOR, width=1.8)
    invented(c, [g(i + 1, v) for i, v in enumerate(w)], colour=ENERGY)
    for i, v in enumerate(w):
        x, y = g(i + 1, v)
        words(c, x, y + (0.32 if v > 20 else -0.32), f"{v}", size=SMALL)
    words(c, 11.2, g(0, 20)[1], "$\\Delta A$ = 20 $kT$", pos="right", color=FACTOR)
    words(c, 10.9, 6.3, "invented", pos="left", size=SMALL, color=GREY)
