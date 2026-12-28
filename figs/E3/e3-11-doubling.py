"""E3, Chapter 11, fig:hur-doubling. The same growth on two scales."""

from _e3_11 import FULL, LIVE, figure, graph, np, page, tens, words


@figure("e3-11-doubling", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two graphs of the same model: 10 cells that double every 20 minutes, for 6 hours. Left, on a plain scale the curve lies on "
            "the axis until about hour 4 and then rises like a wall to 2.6 million. Right, on a scale with powers of ten it is a "
            "straight line from 10 to 2.6 million.")
def doubling(c):
    page(c, FULL, 2.8)
    t = np.linspace(0, 6, 200)
    n = 10 * 2 ** (3 * t)
    f = graph(c, (0, 6.3), (0, 3), (1.2, 1.3, 6.2, 5.6), [0, 1, 2, 3, 4, 5, 6], [0, 1, 2, 3], "time in hours", "cells, in millions")
    f.trace(t, n / 1e6, LIVE, 2.0)
    ticks, names = tens(0, 7)
    q = graph(c, (0, 6.3), (0, 7), (8.2, 1.3, 13.2, 5.6), [0, 1, 2, 3, 4, 5, 6], ticks, "time in hours", "cells, powers of ten", yl=names)
    q.trace(t, np.log10(n), LIVE, 2.0)
    words(c, 13.3, 6.75, "model", pos="left", color="mutedtext")
    words(c, 3.7, 6.75, "a plain scale")
    words(c, 10.4, 6.75, "a scale of factors")
