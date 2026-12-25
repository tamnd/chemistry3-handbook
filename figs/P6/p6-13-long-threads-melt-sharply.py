"""P6, Chapter 13, fig:nei-long-threads. The share of wound links for threads of four lengths."""

from _p6_13 import (
    ENERGY,
    FACTOR,
    FULL,
    MANY,
    SMALL,
    STORE,
    WAY,
    graph,
    page,
    words,
    wound,
)
from chb.figlib import figure


@figure("p6-13-long-threads-melt-sharply", size=(FULL, 2.9), kind="graph",
        alt="Step s from 0.9 to 1.6, share of wound links from 0 to 1. Four rising curves. The thread of 100 links passes one half "
            "near 1.03, the one of 40 near 1.1, the one of 20 near 1.3, and the one of 10 is still below one half at 1.6.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.3, 11.4, 6.3), (0.9, 1.6), (0, 1.05), [0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6], [0, 0.2, 0.4, 0.6, 0.8, 1.0], "step $s$ for one more link", "share of wound links")
    for n, color, dash in ((100, WAY, "solid"), (40, MANY, "dashed"), (20, FACTOR, "solid"), (10, ENERGY, "dashed")):
        c.path([g(0.9 + i / 200, wound(n, 0.9 + i / 200)) for i in range(141)], color=color, width=1.6, dash=dash)
        words(c, *g(1.61, wound(n, 1.6) + {100: 0.03, 40: -0.03, 20: -0.035, 10: 0}[n]), f"{n} links", pos="right", color=color, size=SMALL)
    words(c, *g(0.915, 0.95), "warmer: to the left", pos="right", color=STORE, size=SMALL)
