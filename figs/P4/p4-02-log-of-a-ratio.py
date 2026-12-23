"""P4, Chapter 2, fig:fad-log-of-a-ratio. A run with m = 1.5 in three views, each with the straight line between its ends."""

import math

from _p4_02 import FULL, frame, page, scarce

from chb.figlib import figure

M, END = 1.5, 4.0
VIEWS = (("\\ln[\\mathrm{A}]", lambda a: math.log(a), "#B91C3C"), ("1/[\\mathrm{A}]", lambda a: 1 / a, "#0F6868"),
         ("\\ln([\\mathrm{B}]/[\\mathrm{A}])", lambda a: math.log((a + M - 1) / a), "ink"))


@figure("p4-02-log-of-a-ratio", size=(FULL, 1.95), kind="graph",
        alt="Three graphs of one run, each with a dashed straight line from its first point to its last. The logarithm of A falls and lies below its "
            "dashed line. One over A rises and lies below its dashed line, and it gets steeper. The logarithm of B over A lies on its line.")
def views(c):
    page(c, FULL, 1.95)
    for i, (name, view, col) in enumerate(VIEWS):
        x0 = 0.6 + 4.5 * i
        ys = [view(scarce(M, END * k / 100)) for k in range(101)]
        lo, hi = min(ys), max(ys)
        f = frame(c, (0, END), (lo, hi), (x0, 0.7, x0 + 3.3, 3.85))
        f.axes("t", name, xticks=(), yticks=(), over=0.2)
        c.segment(f(0, ys[0]), f(END, ys[-1]), color="muted", width=0.9, dash="dashed")
        c.path([f(END * k / 100, y) for k, y in enumerate(ys)], color=col, width=1.7)
