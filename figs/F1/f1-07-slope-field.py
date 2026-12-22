"""F1, Chapter 7, fig:req-slope-field. The slope field of dN/dt = -kN with three solutions."""

import math

from _f1_07 import B, K2, field

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-07-slope-field", size=(FULL, 3.3), kind="graph",
        alt="A paper full of short lines, time from 0 to 18 hours and number from 0 to 110. High up the lines fall steeply, low down "
            "they are nearly level. Three falling curves that begin at 100, 70 and 30 follow the lines.")
def slope_field(c):
    f = ph.Frame(c, (0, 18), (0, 110), box=(0, 0, 18.4, 8.4))
    f.axes("t", "N", "h", "", xticks=range(0, 19, 3), yticks=(0, 30, 50, 70, 100), over=0.4)
    assert round(-K2 * 20, 1) == -2.3
    field(c, f, lambda t, y: -K2 * y, [0.5 + i for i in range(18)], [5 + 10 * j for j in range(11)])
    for start in (100, 70, 30):
        c.curve(f.fn(lambda t, start=start: start * math.exp(-K2 * t)), color=B, width=1.7)
        c.points([f(0, start)], color=B, r=3)
    c.view(-1.2, 19.4, -0.9, 9.3)
