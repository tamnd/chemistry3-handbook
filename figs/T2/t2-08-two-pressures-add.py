"""T2, Chapter 8, fig:eqs-two-pressures-add. The partial pressures of benzene and toluene at 92.1 °C and their sum."""

from _t2 import GREY
from _t2_08 import HEAVY, LIGHT, TICKS, boiling_pressure, boils, dot, graph, page, words

from chb.figlib import FULL, figure

T = 273.15 + boils(0.5)[0]
B, S = boiling_pressure(T, "benzene"), boiling_pressure(T, "toluene")
assert (round(B, 3), round(S, 3)) == (1.446, 0.580)


@figure("t2-08-two-pressures-add", size=(FULL, 3.1), kind="graph",
        alt="Pressure against the share of benzene at 92.1 degrees. The line of benzene climbs from zero to 1.45 bar, the line of "
            "toluene falls from 0.58 bar to zero. Their sum is a thicker straight line, and at one half it is 1.013 bar.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.6, 1.4, 9.2, 6.7), (0, 1), (0, 1.6), TICKS, [0, 0.5, 1.0, 1.5], "share of benzene in the liquid", "pressure in bar")
    c.path([g(0, 0), g(1, B)], color=LIGHT, width=1.2)
    c.path([g(0, S), g(1, 0)], color=HEAVY, width=1.2)
    c.path([g(0, S), g(1, B)], color="ink", width=2.2)
    c.path([g(0.5, 0), g(0.5, 1.013)], color=GREY, width=0.8, dash="dashed")
    for v, k in ((0.5 * B, LIGHT), (0.5 * S, HEAVY), (1.013, "ink")):
        dot(c, g(0.5, v), colour=k)
    words(c, 9.5, g(1, B)[1], "the sum", pos="right")
    words(c, 9.5, g(1, 1.18)[1], "benzene", pos="right", colour=LIGHT)
    words(c, 9.5, g(1, 0.12)[1], "toluene", pos="right", colour=HEAVY)
    words(c, *g(0.47, 1.17), "1.013 bar", pos="left")
    words(c, 9.5, g(1, 0.8)[1], ["at half and half", "0.723 bar", "and 0.290 bar"], pos="right", colour="mutedtext")
