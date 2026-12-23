"""S2, Chapter 2, fig:thw-problem-graph. Three rooms and the hours until the ice was a puddle: 6, 3 and 9."""

from _s2 import CM, INK, Art, box, page
from _s2_02 import hour

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-problem-graph", size=(FULL, 2.1), kind="graph",
        alt=("A chart with three rows of small yellow clocks. Each clock is one hour. Room A has 6 clocks, room B has 3 and room C has 9."))
def problem_graph(c):
    page(c, FULL, 2.1)
    a, h = Art(c), (CM * 2.1 - 0.1) / 3
    for k, (room, n) in enumerate((("A", 6), ("B", 3), ("C", 9))):
        y = 0.05 + (2 - k) * h
        a.shape(box(0.05, y + 0.06, CM * FULL - 0.05, y + h - 0.06, 0.2), "#FFFFFF" if k % 2 else "#FFF6E3", "#C9B99C", 1.0)
        c.text((1.5, y + h / 2), "room " + room, size="LARGE", color=INK)
        for i in range(n):
            hour(Art(c, (3.6 + 1.05 * i, y + h / 2), 0.46))
