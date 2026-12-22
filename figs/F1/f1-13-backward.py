"""F1, Chapter 13, fig:num-backward. A forward and a backward step from the same start, with k times step equal to 1.5."""

import math

from _f1_13 import PLUS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

X = 1.5                                                # one unit of the time axis is 1/k
FORWARD, BACK = 1 - X, 1 / (1 + X)
assert (FORWARD, BACK) == (-0.5, 0.4) and abs(1 - X * BACK - BACK) < 1e-12


@figure("f1-13-backward", size=(FULL, 3.0), kind="graph",
        alt="The share that is left against the time. The curve falls from 1. A forward step uses the steep slope of the start and lands at minus 0.5. "
            "A backward step starts at the same place, is flatter, and lands at 0.4. A short piece at the landing place has the same slope as the step.")
def backward(c):
    f = ph.Frame(c, (0, 2.6), (-0.7, 1.05), box=(0, 0, 14, 7.2))
    f.axes("t", r"\mathrm{share\ left}", "", "", xticks=(0, X), xticklabels=["0", r"\Delta t"], yticks=(-0.5, 0, 0.5, 1), over=0.2)
    c.path([f(0, 0), f(2.6, 0)], width=0.8)
    c.curve(f.fn(lambda t: math.exp(-t)), color="ink", width=1.9)
    c.arrow(f(0, 1), f(X, FORWARD), color=PLUS, width=1.4)
    c.arrow(f(0, 1), f(X, BACK), color=ROOT, width=1.7)
    d = 0.42
    c.path([f(X - d, BACK + d * BACK), f(X + d, BACK - d * BACK)], color=ROOT, width=3.4, opacity=0.35)
    c.points([f(0, 1)], color="ink", r=3)
    c.text(f(1.12, -0.25), "forward: slope of the start", pos="left", gap=2, color=PLUS)
    c.text(f(X, BACK + 0.12), "backward: slope of the end", pos="right", gap=2, color=ROOT)
    c.text(f(X, FORWARD), "−0.5", pos="right", gap=6, color=PLUS)
    c.text(f(X - 0.09, BACK + 0.06), "0.4", pos="above", gap=4, color=ROOT)
    c.text(f(2.6, 0.075), "true curve", pos="right", gap=6)
    c.view(-1.0, 17.0, -0.8, 8.0)
