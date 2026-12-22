"""F1, Chapter 7, fig:req-number-or-function. An equation for a number beside an equation for a curve."""

import math

from _f1_07 import B, C, FIELD, K2, short_line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-07-number-or-function", size=(FULL, 2.7), kind="graph",
        alt="Left: a number line from 0 to 8 with a point at 4, the answer of three x equals twelve. Right: a falling curve from 100 "
            "over 18 hours, the answer of a rate equation, with its tangent at three points.")
def number_or_function(c):
    c.label((3.5, 6.9), "3x = 12")
    for i in range(9):
        c.segment((0.875 * i, 3.4), (0.875 * i, 3.15), width=0.8)
        c.text((0.875 * i, 3.1), str(i), pos="below", gap=1)
    c.segment((-0.2, 3.4), (7.2, 3.4), width=0.9)
    c.points([(3.5, 3.4)], color=C, r=4)
    c.arrow((3.5, 5.0), (3.5, 3.75), color=C, width=1.0)
    c.text((3.5, 5.4), "the answer: a number", color=C)
    f = ph.Frame(c, (0, 18), (0, 100), box=(10.6, 0, 19.6, 6.1))
    f.axes("t", "N", "h", "", xticks=(0, 6, 12, 18), yticks=(0, 25, 50, 100), over=0.3)
    c.label((15.6, 6.9), r"\frac{\mathrm{d}N}{\mathrm{d}t} = -k\,N")
    def left(t):
        return 100 * math.exp(-K2 * t)
    assert round(-K2 * 50, 1) == -5.8
    c.curve(f.fn(left), color=B, width=1.6)
    for t in (1, 6, 12):
        short_line(c, f, t, left(t), -K2 * left(t), length=2.2, color=FIELD, width=1.3)
        c.points([f(t, left(t))], color=FIELD, r=2.6)
    c.text(f(7.4, 62), "the answer: a curve", pos="right", gap=0, color=B)
    c.view(-0.6, 20.4, -0.9, 7.8)
