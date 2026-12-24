"""P6, Chapter 13, fig:nei-shape-near-top. The densities of carbon dioxide near the top, in powers of ten."""

from _p6_13 import (
    CRITICAL,
    ENERGY,
    FULL,
    LINE,
    WAY,
    graph,
    log10,
    measured,
    page,
    words,
)
from chb.figlib import figure


@figure("p6-13-shape-near-the-top", size=(FULL, 3.1), kind="graph",
        alt="Distance from the top from 0.1 to 100 K, difference of the densities from 0.05 to 1.5 g/cm³, both in powers of ten. "
            "The points lie on a line of slope 0.350. A second line of slope one half through the last points leaves them on the "
            "left.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.9, 1.3, 12.6, 6.9), (-1.05, 2.05), (-1.4, 0.2), [-1, 0, 1, 2], [-1, 0], "distance from the top in K", "difference of the densities in g/cm³",
              xticklabels=["0.1", "1", "10", "100"], yticklabels=["0.1", "1"])
    pts = [(log10(CRITICAL - t), log10(a - b)) for t, a, b in LINE if CRITICAL - t > 0.05]
    some = pts[::-10]
    near = [p for p in pts if p[0] < 1.0]
    u, v = (sum(p[i] for p in near) / len(near) for i in (0, 1))
    sum((p[0] - u) * (p[1] - v) for p in near) / sum((p[0] - u) ** 2 for p in near)
    c.segment(g(-1.05, v + 0.35 * (-1.05 - u)), g(2.05, v + 0.35 * (2.05 - u)), color=WAY, width=1.4)
    x0 = 1.2
    y0 = v + 0.35 * (x0 - u)
    c.segment(g(-1.05, y0 + 0.5 * (-1.05 - x0)), g(1.75, y0 + 0.5 * (1.75 - x0)), color=ENERGY, width=1.2, dash="dashed")
    measured(c, [g(*p) for p in some if -1.05 <= p[0] <= 2.05])
    words(c, *g(-0.55, -0.62), "slope 0.350", pos="left", color=WAY)
    words(c, *g(-0.2, -0.95), "slope 1/2", pos="right", color=ENERGY)
