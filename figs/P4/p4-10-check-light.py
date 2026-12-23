"""P4, Chapter 10, fig:whl-check-light. Two invented chains and their rates against the light."""

import math

from _p4_10 import BACK, FORWARD, WIDE, frame, page

from chb.figlib import figure


@figure("p4-10-check-light", size=(WIDE, 2.4), kind="graph",
        alt="Two lines that start at the same point, light 1 and rate 1. Line P bends and reaches the rate 2 at 4 times the light. Line Q is "
            "straight and reaches the rate 2 at 2 times the light. The chains are invented.")
def check(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 5), (0, 3), (0.95, 0.95, 8.6, 5.25))
    f.axes("\\text{light}", "\\text{rate}", "", "", xticks=range(6), yticks=range(4), over=0.25)
    f.curve(math.sqrt, 0, 5, color=FORWARD, n=400)
    f.curve(lambda x: x, 0, 3, color=BACK, dash="dashed")
    c.point(f(1, 1), r=2.2)
    c.text(f(4.6, math.sqrt(4.6)), "P", pos="above", gap=4, color=FORWARD)
    c.text(f(2.6, 2.6), "Q", pos="above left", gap=3, color=BACK)
    c.text(f(3.07, 0.5), "invented", pos="right", gap=0, color="muted")
