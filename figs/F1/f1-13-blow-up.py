"""F1, Chapter 13, fig:num-blow-up. A decay with k = 100 per second in steps of 0.030 s: 1, -2, 4, -8, 16."""

import math

from _f1_13 import PLUS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K, DT = 100.0, 0.030
Y = [(1 - K * DT) ** n for n in range(5)]
assert [round(y) for y in Y] == [1, -2, 4, -8, 16]


@figure("f1-13-blow-up", size=(FULL, 3.0), kind="graph",
        alt="The share that is left, on an axis from minus 10 to 18, against the time from 0 to 0.12 seconds. The true curve falls from 1 to nearly 0 in the first 0.05 seconds. "
            "The points of the steps jump from 1 to minus 2, to 4, to minus 8 and to 16.")
def blow_up(c):
    f = ph.Frame(c, (0, 0.125), (-11, 18), box=(0, 0, 14, 7.4))
    f.axes("t", r"\mathrm{share\ left}", "s", "", xticks=(0, 0.03, 0.06, 0.09, 0.12), xticklabels=["0", "0.03", "0.06", "0.09", "0.12"],
           yticks=(-10, -5, 0, 5, 10, 15), over=0.2)
    c.path([f(0, 0), f(0.125, 0)], width=0.8)
    c.path([f(i * DT, y) for i, y in enumerate(Y)], color=PLUS, width=1.4)
    c.points([f(i * DT, y) for i, y in enumerate(Y)], color=PLUS, r=3)
    c.curve(f.fn(lambda t: math.exp(-K * t), 0, 0.125), color="ink", width=2.2)
    for i, (words, pos) in enumerate((("1", "above right"), ("−2", "below"), ("4", "above"), ("−8", "left"), ("16", "left"))):
        c.text(f(i * DT, Y[i]), words, pos=pos, gap=6, color=PLUS)
    c.text(f(0.113, -0.2), "true curve", pos="below", gap=4)
    c.view(-1.0, 16.0, -0.8, 8.4)
