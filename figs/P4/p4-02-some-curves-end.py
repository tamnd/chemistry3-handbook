"""P4, Chapter 2, fig:fad-some-curves-end. How many half-lives until a tenth and until a hundredth is left, for six orders."""

import math

from _p4_02 import COLOUR, NAME, WIDE, frame, page, when

from chb.figlib import figure

ORDERS = (0, 0.5, 1, 1.5, 2, 3)
lg = math.log10


@figure("p4-02-some-curves-end", size=(WIDE, 2.5), kind="graph",
        alt="Six rows for the orders 0, one half, 1, three halves, 2 and 3 on an axis of half-lives with logarithms, from 1 to 100. An open ring marks "
            "a tenth and a filled dot a hundredth. Order 0: 1.8 and 1.98, one half: 2.3 and 3.1, one: 3.3 and 6.6, three halves: 5.2 and 21.7, "
            "two: 9 and 99, three: 33 and an arrow that leaves the picture. A cross bar marks the end for the first two.")
def ends(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 2), (0, 6.6), (1.4, 0.95, 9.6, 5.5))
    f.axes("t/t_{1/2}", "", xticks=(0, lg(2), lg(5), 1, lg(20), lg(50), 2), xticklabels=["1", "2", "5", "10", "20", "50", "100"], yticks=(), over=0.3)
    for i, n in enumerate(ORDERS):
        y, col = 5.9 - i, COLOUR[n]
        a, b = when(n, 0.1), when(n, 0.01)
        c.label((1.15, f(0, y)[1]), NAME[n], pos="left", gap=0, color=col)
        if b <= 100:
            c.segment(f(0, y), f(lg(b), y), color=col, width=1.2)
            c.point(f(lg(b), y), color=col, r=2.4)
        else:
            c.arrow(f(0, y), f(2.05, y), color=col, width=1.2)
        c.point(f(lg(a), y), color=col, hollow=True, r=2.4)
        if n < 1:
            x = lg(when(n, 0.0))
            p, q = f(x, y), f(lg(b), y)
            c.segment(q, p, color=col, width=1.2)
            c.segment((p[0] + 0.04, p[1] - 0.2), (p[0] + 0.04, p[1] + 0.2), color=col, width=2.0)
            c.text((p[0] + 0.2, p[1]), "end", pos="right", gap=0, color=col)
    c.text((0.95, 5.85), "order", pos="center", color="muted")
    c.point((6.6, 5.85), color="ink", hollow=True, r=2.4)
    c.text((6.78, 5.85), "a tenth", pos="right", gap=0)
    c.point((8.35, 5.85), color="ink", r=2.4)
    c.text((8.53, 5.85), "a hundredth", pos="right", gap=0)
