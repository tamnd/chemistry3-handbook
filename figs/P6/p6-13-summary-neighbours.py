"""P6, Chapter 13, fig:nei-summary. The four cases of the chapter, each with its curve."""

from _p6_13 import (
    ENERGY,
    FACTOR,
    FULL,
    GREY,
    MARK,
    SMALL,
    TOP,
    WAY,
    average,
    cell,
    endless,
    graph,
    page,
    sqrt,
    words,
)
from chb.figlib import figure


def lasting(s, a=1e-3):
    """The share of wound links in a thread without end."""
    root = sqrt((1 - s) ** 2 + 4 * a * s)
    big_ = (1 + s + root) / 2
    return s * (1 + (s - 1 + 2 * a) / root) / 2 / big_


@figure("p6-13-summary-neighbours", size=(FULL, 2.7), kind="graph",
        alt="Four small graphs against the temperature. Row: the mark is zero at each temperature. Sheet: the mark falls to zero at "
            "2.27 with a corner. Average neighbour: a dashed curve that falls to zero at 4. Thread: the share of wound links falls "
            "fast, but without a corner.")
def f(c):
    page(c, FULL, 2.7)
    assert [round(100 * lasting(s)) for s in (0.94, 1.06)] == [15, 84]
    for i, (name, below) in enumerate((("row", "no change"), ("sheet", "change at 2.27"), ("average neighbour", "change at 4"), ("thread", "fast, no corner"))):
        x = 0.75 + 3.27 * i
        words(c, x + 1.3, 6.35, name)
        if i in (0, 3):
            for k, m in enumerate("DDDLLD" if i == 0 else "LDDDDL"):
                cell(c, x + 0.1 + 0.4 * k, 5.25, 0.4, m == "D")
        else:
            for u, v in ((0, 1), (1, 0), (0, -1), (-1, 0), (0, 0)):
                cell(c, x + 1.1 + 0.4 * u, 5.25 + 0.4 * v, 0.4, u != 0 or v < 1 or i == 2, pale=i == 2 and (u, v) != (0, 0))
        g = graph(c, (x, 1.6, x + 2.6, 4.3), (0, 5), (0, 1.1), [], [0, 1] if i == 0 else [], "", "", over=0.05)
        if i == 0:
            c.segment(g(0, 0), g(5, 0), color=WAY, width=2.4)
            c.circle(g(0, 1), 0.08, color=WAY, fill=WAY, width=0.4, layer=MARK)
        if i in (1, 2):
            ts = [0.3 + (TOP - 0.3) * (1 - (1 - j / 200) ** 4) for j in range(200)]
            c.path([g(0, 1)] + [g(t, endless(t)) for t in ts] + [g(TOP, 0), g(5, 0)], color="ink" if i == 1 else GREY, width=2.2 if i == 1 else 0.8)
        if i == 2:
            ts = [0.3 + 3.7 * (1 - (1 - j / 60) ** 2) for j in range(60)]
            c.path([g(0, 1)] + [g(t, average(t)) for t in ts] + [g(4, 0), g(5, 0)], color=WAY, width=2.0, dash="dashed")
        if i == 3:
            c.path([g(j / 20, lasting(1.25 - 0.1 * j / 20)) for j in range(101)], color=FACTOR, width=2.2)
        words(c, x + 1.3, 1.15, "warmer", size=SMALL, color=GREY)
        words(c, x + 1.3, 0.5, below, color=ENERGY)
