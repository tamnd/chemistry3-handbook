"""B1, Chapter 8, fig:mmk-lab-curve. The model of an invented hand: 30 n/(8 + n) discs in 30 seconds."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import dot, law, line, say
from chb.figlib import FULL, figure

TRAYS = ((2, 6.0), (5, 11.5), (10, 16.7), (20, 21.4), (40, 25.0))


@figure("b1-08-lab-discs-curve", size=(FULL, 2.8), kind="graph",
        alt="Discs moved in 30 seconds against the discs on the tray. A curve goes through open dots at 6, 11.5, 16.7, 21.4 and 25 for 2, 5, 10, 20 and 40 discs and bends towards a dashed line at 30.")
def draw(c):
    page(c, FULL, 2.8)
    at = graph(c, 1.2, 1.35, 11.6, 4.9, (0, 44), (0, 34), range(0, 41, 5), range(0, 31, 5), "discs on the tray", "discs moved in 30 seconds")
    c.segment(at(0, 30), at(44, 30), width=1.0, dash="dashed")
    line(c, at, lambda n: law(n, 8, 30), 0, 44, PROTEIN, 1.8, power=1.5)
    for n, y in TRAYS:
        assert abs(law(n, 8, 30) - y) < 0.05
        dot(c, at(n, y), PROTEIN, 0.12, fill="white")
    c.path([at(0, 15), at(8, 15), at(8, 0)], color="muted", width=1.0, dash="dotted")
    say(c, at(8.3, 3), "half of the height at 8", colour="mutedtext", gap=2)
    say(c, at(22, 30), "never more than 30: one second for each act", "above", "mutedtext", gap=2)
