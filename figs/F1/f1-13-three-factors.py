"""F1, Chapter 13, fig:num-three-factors. By which factor one step multiplies the share: truth, forward step, backward step."""

import math

from _f1_13 import MINUS, PLUS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-13-three-factors", size=(FULL, 3.1), kind="graph",
        alt="The factor of one step against k times step from 0 to 3.4. The true factor falls from 1 toward 0. The factor of the backward step falls more slowly and stays above 0. "
            "The factor of the forward step is a straight line that is 0 at 1, minus 1 at 2, and minus 2 at 3. The region below minus 1 is shaded and marked: here it explodes.")
def three_factors(c):
    f = ph.Frame(c, (0, 3.4), (-2.2, 1.1), box=(0, 0, 14, 7.6))
    c.polygon([f(0, -2.2), f(3.4, -2.2), f(3.4, -1), f(0, -1)], fill=PLUS, opacity=0.10, color="none", width=0)
    f.axes(r"k\,\Delta t", r"\mathrm{factor\ of\ one\ step}", "", "", xticks=(0, 1, 2, 3), yticks=(-2, -1, 0, 1), over=0.2)
    c.path([f(0, 0), f(3.4, 0)], width=0.8)
    c.curve(f.fn(lambda x: math.exp(-x)), color="ink", width=1.9)
    c.curve(f.fn(lambda x: 1 / (1 + x)), color=ROOT, width=1.7)
    c.path([f(0, 1), f(3.2, -2.2)], color=PLUS, width=1.7)
    c.points([f(2, -1)], color=PLUS, r=3)
    c.text(f(3.4, 0.04), "truth", pos="right", gap=6)
    c.text(f(3.4, 0.27), "backward step", pos="right", gap=6, color=ROOT)
    c.text(f(2.35, -1.2), "forward step", pos="right", gap=6, color=PLUS)
    c.text(f(0.75, -1.6), "here it explodes", pos="center", color=PLUS)
    c.view(-1.0, 18.0, -0.8, 8.4)
