"""P4, Chapter 2, fig:fad-two-orders-for-one-dye. The orders 1 and 0.24 from one start and one first half-life."""

import math

from _p4_02 import BACK, FULL, USED, frame, left, page, when

from chb.figlib import figure

N = 0.24
assert round(when(N, 0.25) - 1, 2) == 0.59


@figure("p4-02-two-orders-for-one-dye", size=(FULL, 2.4), kind="graph",
        alt="Left, two curves of the colour from 1 that cross at one half after one half-life. The curve of order 0.24 reaches a quarter after 1.59 and ends "
            "at 2.4. The curve of order one reaches a quarter after 2. Right, on an axis of logarithms order one is a straight line, and order 0.24 bends down.")
def two(c):
    page(c, FULL, 2.4)
    end = when(N, 0)
    f = frame(c, (0, 4), (0, 1), (1.0, 0.9, 6.0, 5.3))
    f.axes("t/t_{1/2}", "\\text{colour}", xticks=range(5), yticks=(0, 0.25, 0.5, 1), yticklabels=["0", "0.25", "0.5", "1"], over=0.2)
    f.curve(lambda x: left(1, x), 0, 4, color=USED, width=1.7)
    f.curve(lambda x: left(N, x), 0, end, color=BACK, width=1.7, dash="dashed")
    for x in (when(N, 0.25), 2):
        c.helper(f(x, 0), f(x, 0.25))
        c.point(f(x, 0.25), color=BACK if x < 2 else USED, r=2.2)
    c.text(f(2.75, left(1, 2.75)), "order 1", pos="above right", gap=2, color=USED)
    c.text(f(0.55, left(N, 0.55)), "order 0.24", pos="above right", gap=2, color=BACK)
    g = frame(c, (0, 4), (-1.3, 0), (8.3, 0.9, 12.3, 5.3))
    g.axes("t/t_{1/2}", "\\text{colour}", xticks=range(5), yticks=(-1, math.log10(0.5), 0), yticklabels=["0.1", "0.5", "1"], over=0.2)
    g.curve(lambda x: math.log10(left(1, x)), 0, 4, color=USED, width=1.7)
    last = when(N, 10 ** -1.3)
    g.curve(lambda x: math.log10(left(N, x)), 0, last, color=BACK, width=1.7, dash="dashed")
