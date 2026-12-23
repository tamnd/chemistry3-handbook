"""F1, Chapter 7, fig:req-compute-now. One line, four times, four slopes: the curve of B for 0.10 and 0.15 per minute."""

import math

from _f1_07 import A, B, FIELD, P1, P2, START, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def amounts(t):
    return START * math.exp(-P1 * t), START * middle(t, P1, P2)


def slope(t):
    a, b = amounts(t)
    return P1 * a - P2 * b


TIMES = (0, 3, 8.1, 20)
SLOPES = [round(slope(t), 1) for t in TIMES]
assert SLOPES[0] == 6.4 and abs(SLOPES[2]) == 0.0 and SLOPES[1] == 2.8 and SLOPES[3] == -0.8


@figure("f1-07-compute-now", size=(FULL, 2.9), kind="graph",
        alt="The curve of B from 0 up to 19 at 8.1 minutes and down again. Short thick lines touch it at 0, 3, 8.1 and 20 minutes. "
            "Their slopes are 6.4, 2.8, 0 and -0.8 per minute.")
def compute_now(c):
    f = ph.Frame(c, (0, 32), (0, 24), box=(0, 0, 18.0, 6.4))
    f.axes("t", "", "min", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 10, 20), over=0.3)
    c.curve(f.fn(lambda t: amounts(t)[1]), color=B, width=1.6)
    for t, d, words, pos, dx, dy in ((0, 1.6, "6.4", "right", 1.1, 1.6), (3, 1.6, "2.8", "right", 1.1, -0.4), (8.1, 3, "0", "above", 0, 1.0), (20, 3, "-0.8", "right", 0.5, 2.0)):
        y = amounts(t)[1]
        lo = 0 if t == 0 else -d
        c.segment(f(t + lo, y + lo * slope(t)), f(t + d, y + d * slope(t)), color=FIELD, width=2.2)
        c.points([f(t, y)], color=B, r=3)
        c.label(f(t + dx, y + dy), words, pos=pos, gap=0)
    c.text(f(23, 20), "slope per minute", pos="right", gap=0, color=FIELD)
    c.text((0.1, 7.1), "amount of B", pos="right", gap=0, color=B)
    c.view(-0.9, 19.8, -1.1, 7.5)
