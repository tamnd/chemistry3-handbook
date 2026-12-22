"""F1, Chapter 5, fig:are-prob-sketch-area. A height, and empty axes for its area."""

from _f1_05 import CURVE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-05-prob-sketch-area", size=(FULL, 2.6), kind="graph",
        alt="Left: a height that is 2 from x = 0 to x = 2 and then falls in a straight line, through zero at x = 4, to minus 2 at x = 6. "
            "Right: empty axes, x from 0 to 6 and the area from 0 to 7.")
def prob_sketch_area(c):
    f = ph.Frame(c, (0, 6.4), (-2.4, 2.6), box=(0, 0, 6.4, 5.4))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(-2, -1, 0, 1, 2), over=0.3)
    c.segment(f(0, 0), f(6.4, 0), color="muted", width=0.9)
    c.path([f(0, 2), f(2, 2), f(6, -2)], color=CURVE, width=1.8)
    c.label((-0.4, 6.3), "f", pos="right", gap=0)
    c.label((6.4, -1.2), "x", pos="left", gap=0)
    g = ph.Frame(c, (0, 6.4), (0, 7.2), box=(8.6, 0, 15.0, 5.4))
    g.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 1, 2, 3, 4, 5, 6, 7), over=0.3)
    c.text((8.1, 6.3), "area from 0 up to here", pos="right", gap=0)
    c.label((15.0, -1.2), "x", pos="left", gap=0)
