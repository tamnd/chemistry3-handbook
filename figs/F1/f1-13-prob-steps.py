"""F1, Chapter 13, fig:num-prob-steps. Four walks for one decay, with the lengths of the steps left out, for the reader to put in order."""

import math

from _f1_13 import FOURTH, MINUS, PLUS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K = 0.10                                               # per minute
WALKS = (("P", 5, 1 - K * 5, MINUS), ("Q", 15, 1 - K * 15, PLUS), ("R", 2, 1 - K * 2, ROOT), ("S", 5, 1 / (1 + K * 5), FOURTH))
assert [round(w[2], 3) for w in WALKS] == [0.5, -0.5, 0.8, 0.667]


@figure("f1-13-prob-steps", size=(FULL, 3.2), kind="graph",
        alt="A smooth falling curve from 1 to 0.05 over 30 minutes and four broken lines. R lies a little below the curve and has many short pieces. P lies lower and has pieces of 5 minutes. "
            "Q falls to -0.5 at 15 minutes and rises to 0.25 at 30 minutes. S lies above the curve all the time.")
def steps(c):
    f = ph.Frame(c, (0, 30), (-0.6, 1.0), box=(0, 0, 16, 7.6))
    f.axes("t", r"\mathrm{share\ left}", "min", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(-0.5, 0, 0.5, 1), over=0.2)
    c.path([f(0, 0), f(30, 0)], width=0.8)
    c.curve(f.fn(lambda t: math.exp(-K * t)), color="ink", width=2.2)
    for _name, dt, factor, col in WALKS:
        c.path([f(i * dt, factor ** i) for i in range(round(30 / dt) + 1)], color=col, width=1.4)
    c.text(f(18.5, -0.325), "Q", pos="below right", gap=4, color=PLUS)
    c.text(f(5, 0.70), "S", pos="above right", gap=3, color=FOURTH)
    c.text(f(5, 0.50), "P", pos="below left", gap=2, color=MINUS)
    c.path([f(10, 0.8 ** 5), f(12.6, 0.62)], color=ROOT, width=0.6)
    c.points([f(10, 0.8 ** 5)], color=ROOT, r=2.2)
    c.text(f(12.6, 0.62), "R", pos="above right", gap=2, color=ROOT)
    c.text(f(30, math.exp(-3)), "the formula", pos="right", gap=6)
    c.view(-1.4, 19.4, -0.9, 8.4)
