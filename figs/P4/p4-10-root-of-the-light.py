"""P4, Chapter 10, fig:whl-root-light. The rate against the light for a chain with ends in pairs."""

import math

from _p4_10 import FORWARD, GREY, WIDE, frame, page

from chb.figlib import figure


@figure("p4-10-root-of-the-light", size=(WIDE, 2.5), kind="graph",
        alt="The rate against the light, both as multiples of the first value, from 0 to 5. The full line is a root: at 4 times the light it is at "
            "2 times the rate. The dashed straight line is at 4 there.")
def root(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 5), (0, 5), (0.95, 0.95, 8.6, 5.55))
    f.axes("\\text{light}", "\\text{rate}", "", "", xticks=range(6), yticks=range(6), over=0.25)
    f.curve(lambda x: x, 0, 5, color=GREY, dash="dashed")
    f.curve(math.sqrt, 0, 5, color=FORWARD, n=400)
    c.helper(f(4, 0), f(4, 4))
    for y, colour, words in ((2, FORWARD, "2 times"), (4, GREY, "4 times")):
        c.point(f(4, y), color=colour, r=2.6)
        c.text(f(4, y), words, pos="above left" if y == 4 else "below right", gap=4, color=colour, tick=True)
    c.point(f(1, 1), color="ink", r=2.2)
