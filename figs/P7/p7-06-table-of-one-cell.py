"""P7, Chapter 6, fig:ent-table-of-one-cell. Thirteen voltages and a straight line."""

from _p7 import measured, page
from _p7_06 import LINE, POINTS, at, graph, say

from chb.figlib import FULL, figure

assert round(LINE[1], 3) == -0.671


@figure("p7-06-table-of-one-cell", size=(FULL, 2.8), kind="graph",
        alt="Thirteen dots, the standard voltage from 236.55 millivolts at 0 degrees Celsius to 196.49 at 60, near a falling straight line. The dots at both ends lie a little below the line, and "
            "those in the middle a little above it.")
def thirteen(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 60), (190, 240), (1.7, 1.25, 12.6, 6.2), (0, 10, 20, 30, 40, 50, 60), (190, 200, 210, 220, 230, 240), "temperature, °C", "standard voltage, mV")
    f.curve(lambda t: at(LINE, t), 0, 60, width=0.9, color="accent")
    measured(c, [f(t, v) for t, v in POINTS.items()])
    say(c, f(33, 228), "dots: measured in 1954", gap=0)
    say(c, f(33, 223), "line: −0.671 mV/K", gap=0, color="accent")
