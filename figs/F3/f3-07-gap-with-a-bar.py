"""F3, Chapter 7, fig:rep-gap-with-a-bar. Two results whose ranges overlap, and the range of their difference, which does not hold zero."""

import math

from _f3_07 import MEAN, RANGE, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B, H = 11.0, 12.6, 1.0
D, HD = B - A, math.sqrt(2) * H
assert A + H > B - H and (f"{D - HD:.1f}", f"{D + HD:.1f}") == ("0.2", "3.0")


@figure("f3-07-gap-with-a-bar", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Above, an axis from 10 to 14 with two results, 11.0 and 12.6, each with a bar of plus and minus 1.0; the bars overlap between 11.6 "
            "and 12.0. Below, an axis from 0 to 4 with the difference 1.6 and its bar from 0.2 to 3.0, which does not reach zero.")
def gap_with_a_bar(c):
    f = ph.Frame(c, (-0.3, 6.0), (-1.2, 9.6))

    def axis(y, start):
        c.segment(tuple(f(-0.2, y)), tuple(f(4.2, y)), color="ink", width=0.7)
        for k in range(5):
            c.segment(tuple(f(k, y)), tuple(f(k, y + 0.2)), color="ink", width=0.7)
            c.text(f(k, y - 0.6), str(start + k), pos="center")

    def bar(x, h, y, colour, words):
        c.segment(tuple(f(x - h, y)), tuple(f(x + h, y)), color=colour, width=2.2)
        c.point(f(x, y), color=colour, r=2.8)
        c.text(f(4.35, y), words, pos="right", gap=0, color=colour)

    axis(5.2, 10)
    bar(A - 10, H, 6.6, READ, "laboratory 1")
    bar(B - 10, H, 8.0, MEAN, "laboratory 2")
    axis(0, 0)
    c.path([f(0, 0), f(0, 2.9)], color="ink", width=0.9, dash="dashed")
    bar(D, HD, 1.6, RANGE, "the difference")
