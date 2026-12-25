"""P6, Chapter 13, fig:nei-agreement-fades. The powers of tanh K against the distance."""

from _p6_13 import (
    ENERGY,
    FACTOR,
    FULL,
    MANY,
    MARK,
    SMALL,
    WAY,
    graph,
    page,
    tanh,
    words,
)
from chb.figlib import figure


@figure("p6-13-agreement-fades-in-a-row", size=(FULL, 2.8), kind="graph",
        alt="Distance of two squares from 0 to 20, agreement from 0 to 1. Four falling curves with dots at whole distances. K = 0.2 "
            "is near zero after 3 steps, K = 0.5 after 6, K = 1 after 16. K = 2 is still 0.48 at 20 steps.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.5, 1.3, 11.3, 6.2), (0, 20.6), (0, 1.05), [0, 5, 10, 15, 20], [0, 0.2, 0.4, 0.6, 0.8, 1.0], "distance of the two squares, in steps",
              "agreement")
    looks = ((2, MANY, "solid"), (1, WAY, "dashed"), (0.5, ENERGY, "solid"), (0.2, FACTOR, "dashed"))
    for k, color, dash in looks:
        pts = [g(d, tanh(k) ** d) for d in range(21)]
        c.path(pts, color=color, width=1.2, dash=dash)
        for p in pts:
            c.circle(p, 0.055, color=color, fill=color, width=0.3, layer=MARK)
    words(c, *g(20.6, 0.5), "$K = 2$", pos="right", color=MANY)
    words(c, *g(5.6, 0.33), "$K = 1$", pos="right", color=WAY)
    words(c, *g(2.55, 0.17), "$K = 0.5$", pos="right", color=ENERGY)
    words(c, *g(0.2, 0.075), "$0.2$", pos="right", color=FACTOR, size=SMALL)
    assert f"{tanh(2) ** 20:.2f}" == "0.48"
