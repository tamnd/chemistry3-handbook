"""P6, Chapter 4, fig:mon-gift. Twice the room, twice the states, and the pressure as the slope of a logarithm."""

from _p6_04 import ENERGY, FACTOR, FULL, SMALL, WAY, arrow, card, graph, log, page, rect, words

from chb.figlib import figure


def chairs(c, x, y, columns, rows, a):
    """A box full of states."""
    rect(c, x, y, x + a * columns, y + a * rows, width=1.4)
    for i in range(columns):
        for j in range(rows):
            c.circle((x + a * (i + 0.5), y + a * (j + 0.5)), 0.035, color=WAY, width=0.5, fill="white")


@figure("p6-04-gas-law-as-a-gift", size=(FULL, 2.9), kind="drawing",
        alt="Left, a box with 100 states and under it a box twice as large with 200 states. Right, the logarithm of the volume "
            "against the volume, with two tangents: at the volume one the slope is one, at the volume two it is one half. "
            "Under it: the pressure is NkT times the slope, NkT/V.")
def f(c):
    page(c, FULL, 2.9)
    chairs(c, 0.6, 4.3, 10, 10, 0.22)
    chairs(c, 0.6, 1.2, 20, 10, 0.22)
    words(c, 3.1, 5.6, "room $V$", pos="right")
    words(c, 3.1, 5.1, "$q$ states", pos="right", color=WAY)
    arrow(c, (1.7, 4.15), (1.7, 3.55), width=1.4)
    words(c, 2.8, 0.75, "room $2V$, $2q$ states", color=WAY)
    f = graph(c, (6.9, 2.45, 12.6, 6.2), (0.4, 3), (-1.0, 1.4), (1, 2, 3), (-1, 0, 1), "volume, as a multiple of $V$",
              r"$\ln q$, up to a constant")
    f.curve(lambda v: log(v), 0.4, 3, color=FACTOR, width=1.8)
    for v, a, b in ((1, 0.55, 1.75), (2, 1.2, 2.9)):
        c.segment(f(a, log(v) + (a - v) / v), f(b, log(v) + (b - v) / v), color=ENERGY, width=1.2, dash="dashed")
        c.circle(f(v, log(v)), 0.08, color=ENERGY, width=0.6, fill=ENERGY)
    words(c, *(f(1, 0) + (0.2, -0.35)), "slope 1", pos="right", color=ENERGY, size=SMALL)
    words(c, *(f(2, log(2)) + (0.1, -0.4)), "slope $1/2$", pos="right", color=ENERGY, size=SMALL)
    card(c, 6.9, 0.3, 12.9, 1.15, r"pressure = $NkT\,\times$ slope = $NkT/V$", color=ENERGY)
