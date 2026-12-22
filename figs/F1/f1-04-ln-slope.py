"""F1, Chapter 4, fig:slo-ln-slope. The graph of e to the y, turned over, is the graph of ln x, and its slope is 1/x."""

import math

from _f1_04 import AIR, OTHER, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

E1 = math.e


@figure("f1-04-ln-slope", size=(FULL, 2.7), kind="graph",
        alt="Two graphs. The first is e to the y against y, with the point at y equal to 1 and height 2.72. The triangle below its "
            "touching line has the run 1 and the rise 2.72. The second is the same curve with its axes exchanged, ln x "
            "against x. The triangle at the point 2.72 has the run 2.72 and the rise 1, so its slope is 1 over 2.72.")
def ln_slope(c):
    f = ph.Frame(c, (0, 2), (0, 6), box=(0, 0, 5.6, 6.6))
    f.axes("y", "x", "", "", xticks=(0, 1, 2), yticks=(0, 1, 2, 3, 4, 5, 6), over=0.4)
    c.curve(f.fn(math.exp, 0, math.log(6)), color=AIR, width=1.5)
    c.path([f(0, 0), f(1, 0), f(1, E1)], closed=True, color=SLOPE, width=1.0)
    c.point(f(1, E1), color=SLOPE, r=2.5)
    c.label(f(0.5, 0.05), "1", pos="above", color=SLOPE)
    c.label(f(1, 1.3), "2.72", pos="right", color=SLOPE, gap=4)
    c.label(f(0.35, 5.2), r"x = \mathrm{e}^{y}", pos="right", color=AIR, gap=0)
    g = ph.Frame(c, (0, 6), (0, 2), box=(9.6, 0, 19.4, 5.2))
    g.axes("x", "y", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 1, 2), over=0.4)
    c.curve(g.fn(math.log, 1, 6), color=AIR, width=1.5)
    c.path([g(0, 0), g(E1, 0), g(E1, 1)], closed=True, color=OTHER, width=1.0)
    c.point(g(E1, 1), color=OTHER, r=2.5)
    c.label(g(1.7, 0.02), "2.72", pos="above", color=OTHER)
    c.label(g(E1, 0.42), "1", pos="right", color=OTHER, gap=4)
    c.label(g(0.7, 1.75), r"y = \ln x", pos="right", color=AIR, gap=0)
