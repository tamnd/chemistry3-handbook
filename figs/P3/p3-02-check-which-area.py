"""P3, Chapter 2, fig:acc-check-area. Three paths from A to B for the check question."""

import numpy as np
from _p3 import STRUT
from _p3_02 import COOL, HOT, STEEL

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = (1.0, 3.0), (3.0, 1.0)


@figure("p3-02-check-which-area", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="Pressure against volume with the states A, high on the left, and B, low on the right. Path 1 goes right and then down. Path 2 is a curve. Path 3 goes down and then right.")
def paths(c):
    ph.plot_frame(c, 0, 4, 0, 3.6, x="V", y="p", xticks=(), yticks=(), grid=False)
    curve = [(v, 3.0 / v) for v in np.linspace(1, 3, 60)]
    for pts, colour, name, at, place in (([A, (3, 3), B], HOT, "1", (2.0, 3.0), "above"), (curve, STEEL, "2", (1.75, 1.72), "above right"), ([A, (1, 1), B], COOL, "3", (2.0, 1.0), "below")):
        c.path(pts, color=colour, width=2.0)
        c.text(at, STRUT + name, pos=place, color=colour, gap=4)
        m = len(pts) // 2
        if len(pts) == 3:
            c.arrow(((pts[0][0] + pts[1][0]) / 2 - (0.05 if name == "1" else 0), (pts[0][1] + pts[1][1]) / 2), ((pts[0][0] + pts[1][0]) / 2 + (0.1 if name == "1" else 0), (pts[0][1] + pts[1][1]) / 2 - (0 if name == "1" else 0.1)), color=colour, width=2.0)
            c.arrow(((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2), ((pts[1][0] + pts[2][0]) / 2 + (0 if name == "1" else 0.1), (pts[1][1] + pts[2][1]) / 2 - (0.1 if name == "1" else 0)), color=colour, width=2.0)
        else:
            c.arrow(pts[m], pts[m + 3], color=colour, width=2.0)
    c.point(A, color="ink", r=3.6)
    c.point(B, color="ink", r=3.6)
    c.text(A, STRUT + "A", pos="left", gap=5)
    c.text(B, STRUT + "B", pos="right", gap=5)
