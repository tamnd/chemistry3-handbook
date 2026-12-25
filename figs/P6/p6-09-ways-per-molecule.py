"""P6, Chapter 9, fig:lef-ways-per-molecule. The ways for each molecule against the size of the sheet."""

from _p6_09 import (
    FULL,
    GREY,
    LIEB,
    MANY,
    MARK,
    SMALL,
    STORE,
    each,
    graph,
    page,
    tint,
    words,
)
from chb.figlib import figure


@figure("p6-09-ways-per-molecule", size=(FULL, 2.7), kind="graph",
        alt="Molecules in the sheet from 0 to 40, ways for each molecule from 1.4 to 2.1. Five dots fall: 2.060 at 4, 1.742 at 9, 1.648 at "
            "16, 1.608 at 25, 1.587 at 36. A line at 1.5396, Lieb, and a dashed line at 1.5, Pauling.")
def f(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.5, 1.3, 9.9, 6.0), (0, 42), (1.4, 2.12), [0, 10, 20, 30, 40], [1.4, 1.6, 1.8, 2.0], "molecules in the sheet",
              "ways for each molecule")
    c.segment(g(0, LIEB), g(42, LIEB), color=MANY, width=1.5)
    c.segment(g(0, 1.5), g(42, 1.5), color=STORE, width=1.2, dash="dashed")
    for n in (4, 9, 16, 25, 36):
        c.circle(g(n, each(n)), 0.11, color=MANY, fill=tint(MANY, 0.3), width=1.0, layer=MARK)
        words(c, *g(n + 0.9, each(n) + 0.028), f"{each(n):.3f}", pos="right", size=SMALL)
    x = 10.1
    words(c, x, g(0, 1.565)[1], "Lieb: 1.5396", pos="right", color=MANY)
    words(c, x, g(0, 1.485)[1], "Pauling: 1.5", pos="right", color=STORE)
    words(c, *g(41, 1.93), "each dot: all ways counted", pos="left", size=SMALL, color=GREY)
