"""F1, Chapter 13, fig:num-heun. The method of Heun: try the step, look at the slope there, and go with the mean of both."""

import math

from _f1_13 import MINUS, PLUS, RATE, ROOT, decay, heun

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DT = 5.0
S1 = -RATE
TRY = 1 + DT * S1
S2 = -RATE * TRY
LAND = 1 + DT * (S1 + S2) / 2
assert abs(LAND - heun(decay, 1.0, 0.0, DT, 1)[-1]) < 1e-12
assert f"{TRY:.2f} {S2:.4f} {(S1 + S2) / 2:.4f} {LAND:.3f}" == "0.55 -0.0495 -0.0698 0.651"


@figure("f1-13-heun", size=(FULL, 2.9), kind="graph",
        alt="The same curve and the same step of 5 minutes. A first try with the slope of the start lands at 0.55, below the curve. At this place a short piece shows "
            "the new slope, which is flatter. A line with the mean of the two slopes starts again at 1 and lands at 0.651, close to the curve at 0.638.")
def heun_step(c):
    f = ph.Frame(c, (0, 8), (0.4, 1.05), box=(0, 0, 14, 7))
    f.axes("t", r"\mathrm{share\ left}", "min", "", xticks=(0, 5), yticks=(0.4, 0.6, 0.8, 1), over=0.2)
    c.curve(f.fn(lambda t: math.exp(-RATE * t), 0, 8), color="ink", width=1.9)
    c.path([f(0, 1), f(DT, TRY)], color=PLUS, width=1.2, dash="dashed")
    c.points([f(DT, TRY)], color=PLUS, r=2.8)
    c.path([f(DT - 1.3, TRY - 1.3 * S2), f(DT + 1.3, TRY + 1.3 * S2)], color=MINUS, width=1.9)
    c.arrow(f(0, 1), f(DT, LAND), color=ROOT, width=1.7)
    c.points([f(0, 1)], color="ink", r=3)
    c.text(f(1.9, 0.76), "1. first try", pos="left", gap=0, color=PLUS)
    c.text(f(DT - 1.4, 0.6), "2. the slope there", pos="left", gap=4, color=MINUS)
    c.text(f(DT + 0.1, 0.675), "3. once more, with the mean: 0.651", pos="right", gap=4, color=ROOT)
    c.text(f(7.0, 0.55), "true curve", pos="right", gap=4)
    c.view(-1.0, 17.2, -0.8, 7.8)
