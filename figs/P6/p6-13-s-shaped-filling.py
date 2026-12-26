"""P6, Chapter 13, fig:nei-s-shaped. The filling curve of the ring of four for three bonuses."""

from _p6_13 import ENERGY, FACTOR, FULL, GREY, MANY, decades, full, graph, page, words
from chb.figlib import figure


@figure("p6-13-s-shaped-filling", size=(FULL, 2.9), kind="graph",
        alt="Pressure from 0.01 to 100 in powers of ten, share of full places from 0 to 1. Three rising curves cross at pressure 1 "
            "and one half. The larger the bonus, the steeper the middle part.")
def f(c):
    page(c, FULL, 2.9)
    at, names = decades(-2, 2)
    g = graph(c, (1.5, 1.3, 11.2, 6.4), (-2, 2), (0, 1.05), at, [0, 0.25, 0.5, 0.75, 1.0], "pressure, as a multiple of the one that fills half", "share of full places",
              xticklabels=names, yticklabels=["0", "0.25", "0.5", "0.75", "1"])
    for b, color, dash in ((1, FACTOR, "solid"), (3, MANY, "dashed"), (9, ENERGY, "solid")):
        c.path([g(u / 50, full(10 ** (u / 50), b)) for u in range(-100, 101)], color=color, width=1.6, dash=dash)
    words(c, *g(0.62, 0.72), "$b = 1$", pos="right", color=FACTOR)
    words(c, *g(-1.3, 0.25), "$b = 3$", pos="right", color=MANY)
    c.segment(g(-0.86, 0.22), g(-0.42, 0.18), color=MANY, width=0.5)
    words(c, *g(0.02, 0.93), "$b = 9$", pos="left", color=ENERGY)
    c.segment(g(-0.02, 0.92), g(0.42, 0.915), color=ENERGY, width=0.5)
    c.segment(g(-2, 0.5), g(0, 0.5), color=GREY, width=0.6, dash="dashed")
    c.segment(g(0, 0), g(0, 0.5), color=GREY, width=0.6, dash="dashed")
