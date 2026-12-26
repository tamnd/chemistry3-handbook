"""B1, Chapter 7, fig:enz-field. S and P turn into each other: four runs, with and without an enzyme that is a million times faster."""

import math

from _b1 import RIGHT, STRUT, page
from _b1_07 import GREY, HOUR, graph
from chb.figlib import FULL, figure

THERE, BACK, FACTOR = 4e-6, 1e-6, 1e6                      # 1/s, 1/s
END = 100 * THERE / (THERE + BACK)
HALF = math.log(2) / (THERE + BACK)
assert round(END) == 80 and round(HALF / HOUR) == 39 and round(HALF / FACTOR, 2) == 0.14
TICKS = {-2: "0.01 s", 0: "1 s", math.log10(60): "1 min", math.log10(HOUR): "1 h", math.log10(24 * HOUR): "1 day"}


def share(log_t, start, factor=1.0):
    """P in percent at 10^log_t seconds."""
    return END + (start - END) * math.exp(-(THERE + BACK) * factor * 10 ** log_t)


@figure("b1-07-field-both-ways", size=(FULL, 2.75), kind="graph",
        alt="Percent of P against the time, with steps of ten along the axis. Two green curves with the enzyme, one from 0 and one from 100 percent P, "
            "meet at 80 percent after about a second. Two grey curves without it, from the same two beginnings, stay flat for hours and meet at the "
            "same 80 percent after some days.")
def draw(c):
    page(c, FULL, 2.75)
    at = graph(c, 1.5, 1.35, 11.4, 4.8, (-2.6, 6.6), (0, 100), list(TICKS), (0, 20, 40, 60, 80, 100), "time, on a scale of powers of ten",
               "P in percent", fx=lambda t: TICKS[t])
    c.segment(at(-2.6, END), at(6.6, END), color="ink", width=0.9, dash="dashed")
    grid = [-2.6 + 9.2 * k / 240 for k in range(241)]
    for start in (0, 100):
        c.path([at(t, share(t, start)) for t in grid], color=GREY, width=2.0)
        c.path([at(t, share(t, start, FACTOR)) for t in grid], color=RIGHT, width=2.4)
    c.text(at(-0.72, 28), STRUT + "with the enzyme", pos="right", color=RIGHT, gap=3)
    c.text(at(4.72, 28), STRUT + "without it", pos="left", color=GREY, gap=3)
    c.text(at(0.9, 7), STRUT + "from pure S", pos="right", color="mutedtext", gap=2)
    c.text(at(0.9, 93), STRUT + "from pure P", pos="right", color="mutedtext", gap=2)
