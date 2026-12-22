"""F1, Chapter 13, fig:num-three-steps. The same decay with three lengths of the step: k times step is 0.5, 1.5 and 3."""

import math

from _f1_13 import MINUS, PLUS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CASES = ((0.5, 12, ROOT, "it follows"), (1.5, 4, MINUS, "it swings and calms down"), (3.0, 2, PLUS, "it explodes"))


@figure("f1-13-three-steps", size=(FULL, 2.4), kind="graph",
        alt="Three plots of the same falling curve. Left, with k times step equal to 0.5, the points lie a little below the curve. "
            "In the middle, with 1.5, they jump over zero and back, minus 0.5, 0.25, and come to rest. Right, with 3, they go to minus 2 and then to 4 and leave the plot.")
def three_steps(c):
    for i, (x, n, col, words) in enumerate(CASES):
        x0 = 7.2 * i
        f = ph.Frame(c, (0, 6), (-2.2, 2.2), box=(x0, 0, x0 + 5.8, 5.0))
        f.axes("kt" if i == 2 else "", "", "", "", xticks=(0, 2, 4, 6), yticks=(-2, -1, 0, 1, 2), over=0.15)
        c.path([f(0, 0), f(6, 0)], width=0.8)
        c.curve(f.fn(lambda t: math.exp(-t)), color="ink", width=1.7)
        y = [(1 - x) ** j for j in range(n + 1)]
        p = [(j * x, v) for j, v in enumerate(y)]
        if x == 3.0:                                   # the way to 4 is cut at the top of the frame
            s = (2.2 - y[1]) / (y[2] - y[1])
            p = [p[0], p[1], (3 + 3 * s, 2.2)]
        c.path([f(*q) for q in p], color=col, width=1.4, arrow="->" if x == 3.0 else None)
        c.points([f(*q) for q in (p[:2] if x == 3.0 else p)], color=col, r=2.6)
        c.label((x0 + 2.9, 5.5), rf"k\,\Delta t = {x:g}", pos="center", color=col)
        c.text((x0 + 2.9, -1.05), words, pos="center", color=col)
    c.view(-0.9, 20.8, -1.5, 6.2)
