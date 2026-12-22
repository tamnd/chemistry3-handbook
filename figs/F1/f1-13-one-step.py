"""F1, Chapter 13, fig:num-one-step. One step of 5 minutes along the slope at its start, and what it misses."""

import math

from _f1_13 import PLUS, RATE, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T, DT = 0.0, 5.0                                       # minutes
LAND, TRUE = 1 - RATE * DT, math.exp(-RATE * DT)
assert f"{LAND:.2f} {TRUE:.3f} {TRUE - LAND:.3f}" == "0.55 0.638 0.088"


@figure("f1-13-one-step", size=(FULL, 2.9), kind="graph",
        alt="The share that is left, against the time from 0 to 8 minutes. The curve falls from 1 and bends upward. From its start a straight line with the slope "
            "of the start goes down for 5 minutes and lands at 0.55. The curve is at 0.638 there. The gap between them is marked as the miss of one step.")
def one_step(c):
    f = ph.Frame(c, (0, 8), (0.4, 1.05), box=(0, 0, 14, 7))
    f.axes("t", r"\mathrm{share\ left}", "min", "", xticks=(0, 5), yticks=(0.4, 0.6, 0.8, 1), over=0.2)
    c.curve(f.fn(lambda t: math.exp(-RATE * t), 0, 8), color="ink", width=1.9)
    c.path([f(0, 1), f(DT, 1)], color="muted", width=0.8, dash="dashed")
    c.path([f(DT, 1), f(DT, TRUE)], color="muted", width=0.8, dash="dashed")
    c.arrow(f(0, 1), f(DT, LAND), color=PLUS, width=1.6)
    c.path([f(DT, LAND), f(DT, TRUE)], color=ROOT, width=2.4)
    c.points([f(0, 1)], color=PLUS, r=3)
    c.points([f(DT, TRUE)], color="ink", r=3)
    c.text(f(2.5, 1.0), "the step: 5 min", pos="above", gap=4, color="muted")
    c.text(f(DT, 0.84), "change: slope times step", pos="right", gap=6, color="muted")
    c.text(f(1.9, 0.78), "slope of the start", pos="left", gap=0, color=PLUS)
    c.text(f(DT, 0.5), "the miss: 0.088", pos="right", gap=6, color=ROOT)
    c.text(f(DT, LAND), "0.55", pos="left", gap=9, color=PLUS)
    c.text(f(7.0, 0.545), "true curve", pos="right", gap=4)
    c.view(-1.0, 16.4, -0.8, 7.8)
