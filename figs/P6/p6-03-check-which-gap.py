"""P6, Chapter 3, fig:prt-check-gap. Two humps, to read the gaps from."""

from _p6_03 import FACTOR, FULL, MANY, graph, page, two_states, words

from chb.figlib import figure


@figure("p6-03-check-which-gap", size=(FULL, 2.7), kind="graph",
        alt="Two humps of the heat capacity against the temperature from 0 to 100 K. Hump A, a full line, has its "
            "top at 10 K. Hump B, a dashed line, has its top at 40 K. Both tops are 0.44 R high.")
def f(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.5, 1.35, 12.4, 5.7), (0, 100), (0, 0.5), range(0, 101, 10), (0, 0.2, 0.4), "temperature / K",
              "heat capacity / $R$")
    for gap, top, color, dash, s in ((24, 10, FACTOR, "solid", "A"), (96, 40, MANY, "dashed", "B")):
        heat = lambda t: two_states(gap / t)[2] if t > gap / 60 else 0.0
        assert abs(max((t / 100 for t in range(100, 9000)), key=heat) - top) < 0.05
        f.curve(heat, 0, 100, color=color, width=1.5, dash=dash, n=400)
        words(c, *(f(top, 0.44) + (0.0, 0.3)), s, color=color)
