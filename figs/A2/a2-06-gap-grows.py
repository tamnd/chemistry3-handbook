"""A2, Chapter 6, fig:cnm-gap-grows. The frequency of the gap against the field: 42.577 MHz per tesla for the proton and 10.708 for
carbon-13, with the values at 9.40 T."""

from _a2 import CARBON, PROTON, page
from _a2_06 import Graph, words

from chb.figlib import FULL, figure

H = 2.6
P, C = 42.577, 10.708
assert round(9.40 * P, 1) == 400.2 and round(9.40 * C, 1) == 100.7 and round(9.395 * C, 1) == 100.6


@figure("a2-06-gap-grows", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of frequency in megahertz against field in tesla, from 0 to 12 tesla. Two straight lines from zero: the proton is steep, carbon has a quarter of the slope. "
            "At 9.40 tesla the marks stand at 400 and 101 megahertz.")
def gap_grows(c):
    page(c, FULL, H)
    g = Graph(c, (1.3, 10.6, 1.15, 5.9), (0, 12), (0, 520), (0, 2, 4, 6, 8, 10, 12), (0, 100, 200, 300, 400, 500), "field in T", "frequency in MHz")
    for k, colour, name, dash in ((P, PROTON, "proton, $^{1}$H", "solid"), (C, CARBON, "carbon, $^{13}$C", "solid")):
        c.segment(g.at(0, 0), g.at(12, 12 * k), color=colour, width=1.8, dash=dash)
        words(c, 10.7, g.y(12 * k), name, colour, pos="right")
        c.circle(g.at(9.4, 9.4 * k), 0.09, color=colour, fill=colour)
        words(c, g.x(9.4) - 0.1, g.y(9.4 * k) + 0.3, f"{9.4 * k:.0f} MHz", colour, pos="left")
    c.segment(g.at(9.4, 0), g.at(9.4, 9.4 * P), color="muted", width=0.5, dash="dashed")
    words(c, g.x(9.4) + 0.1, 1.55, "9.40 T", "mutedtext", pos="right")
