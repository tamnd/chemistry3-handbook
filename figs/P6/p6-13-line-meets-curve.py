"""P6, Chapter 13, fig:nei-line-meets-curve. The two sides of the equation of the average neighbour."""

from _p6_13 import (
    FACTOR,
    FULL,
    GREY,
    MANY,
    MARK,
    SMALL,
    STORE,
    WAY,
    average,
    graph,
    page,
    tanh,
    words,
)
from chb.figlib import figure


@figure("p6-13-line-meets-curve", size=(FULL, 3.0), kind="graph",
        alt="Mark m from -1 to 1 on both axes. A straight line through zero and three S-shaped curves. At kT = 2.5 the curve meets "
            "the line at -0.89, 0 and 0.89. At 4 it touches the line at zero. At 5 it meets it only at zero.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.3, 9.9, 6.7), (-1.05, 1.05), (-1.05, 1.05), [-1, -0.5, 0, 0.5, 1], [-1, -0.5, 0, 0.5, 1], "mean mark $m$ of the neighbours",
              "mean mark of the square")
    c.segment(g(-1.05, 0), g(1.05, 0), color=GREY, width=0.4)
    c.segment(g(0, -1.05), g(0, 1.05), color=GREY, width=0.4)
    c.segment(g(-1.02, -1.02), g(1.02, 1.02), color=STORE, width=1.6)
    for t, color, dash in ((2.5, MANY, "solid"), (4, FACTOR, "dashed"), (5, WAY, "solid")):
        c.path([g(i / 50, tanh(4 * i / 50 / t)) for i in range(-52, 53)], color=color, width=1.5, dash=dash)
        words(c, 10.1, {2.5: 6.25, 4: 5.35, 5: 4.75}[t], rf"$kT = {t}\,\varepsilon_\mathrm{{n}}$", pos="right", color=color)
    words(c, 10.1, 6.72, "line: both equal", pos="right", color=STORE, size=SMALL)
    m = average(2.5)
    for v in (-m, 0, m):
        c.circle(g(v, v), 0.1, color=MANY, fill="white", width=1.4, layer=MARK)
    words(c, 10.1, 1.75, f"rings: $m = 0$ and $\\pm{m:.2f}$", pos="right", color=MANY, size=SMALL)
    assert f"{m:.2f}" == "0.89", m
