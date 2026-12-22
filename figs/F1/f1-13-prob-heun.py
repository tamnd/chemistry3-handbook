"""F1, Chapter 13, fig:num-prob-heun. The loss in one step as an area under the curve of the rate: a rectangle and a slanted top."""

import math

from _f1_13 import MINUS, PLUS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def rate(x):
    return math.exp(-x)


@figure("f1-13-prob-heun", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of a rate that falls from 1 to 0.37 during one step. Left, a rectangle with the height of the start covers the area under the curve and a large piece above it. "
            "Right, a shape with a slanted top from the first rate to the last one; between the slanted top and the curve is only a thin sliver.")
def prob_heun(c):
    for i, (col, name) in enumerate(((PLUS, "one slope, at the start"), (MINUS, "two slopes, start and end"))):
        f = ph.Frame(c, (0, 1.15), (0, 1.15), box=(10.4 * i, 0, 10.4 * i + 7.6, 6))
        f.axes(r"\mathrm{time}", r"\mathrm{rate}", "", "", xticks=(0, 1), xticklabels=["0", r"\Delta t"], yticks=(), over=0.2)
        top = [f(k / 60, rate(k / 60)) for k in range(61)]
        last = 1.0 if i == 0 else rate(1)
        c.polygon([f(0, 0), *top, f(1, 0)], fill="#E4E7EA", color="none", width=0)
        c.polygon([*top, f(1, last), f(0, 1)], fill="#EBC4B2" if i == 0 else "#B9CDDF", color="none", width=0)
        c.path([f(0, 1), f(1, last), f(1, 0)], color=col, width=1.4)
        c.curve(top, color="ink", width=1.8)
        c.text(f(0.5, 1.33), name, gap=0, color=col)
        c.text(f(0.45, 0.28), "true loss", gap=0)
    c.text((7.9, 4.0), "too much", pos="right", gap=0, color=PLUS)
    c.view(-0.9, 19.4, -0.9, 7.6)
