"""T2, Chapter 8, fig:eqs-lens-to-diagram. One horizontal line of the lens becomes one point of the square."""

from _t2 import GREY, MOLECULES, STILL, WATER
from _t2_08 import boils, dot, graph, page, words

from chb.figlib import FULL, figure

LENS = [(k / 50, *boils(k / 50)) for k in range(51)]


@figure("t2-08-lens-to-diagram", size=(FULL, 3.15), kind="graph",
        alt="On the left the lens with a horizontal line at 92.1 degrees and its two ends 0.50 and 0.71. On the right the square with "
            "the curve of the same pair, and one point at 0.50 to the right and 0.71 upward.")
def views(c):
    page(c, FULL, 3.15)
    g = graph(c, (1.25, 1.4, 6.05, 6.2), (0, 1), (78, 113), [0, 0.5, 1], [80, 90, 100, 110], "share of benzene", "temperature in °C")
    c.path([g(x, t) for x, t, _ in LENS], color=STILL, width=1.8)
    c.path([g(y, t) for _, t, y in LENS], color=WATER, width=1.8)
    f = graph(c, (8.2, 1.4, 13.0, 6.2), (0, 1), (0, 1), [0, 0.5, 1], [0, 0.5, 1], "$x$, in the liquid", "$y$, in the vapour")
    c.path([f(0, 0), f(1, 1)], color=GREY, width=0.9)
    c.path([f(x, y) for x, _, y in LENS], color=MOLECULES, width=1.8)
    t, y = boils(0.5)
    c.segment(g(0.5, t), g(y, t), color="ink", width=1.4)
    for x, k in ((0.5, STILL), (y, WATER)):
        c.segment(g(x, 78), g(x, t), color=k, width=0.8, dash="dashed")
        dot(c, g(x, t), colour=k)
    c.segment(f(0.5, 0), f(0.5, y), color=STILL, width=0.8, dash="dashed")
    c.segment(f(0, y), f(0.5, y), color=WATER, width=0.8, dash="dashed")
    dot(c, f(0.5, y))
    words(c, 6.4, 7.4, "one line here is one point there")
    c.arrow((6.2, 4.3), (7.1, 4.3), color="ink", width=1.6)
