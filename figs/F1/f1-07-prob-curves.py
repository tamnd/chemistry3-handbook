"""F1, Chapter 7, fig:req-prob-curves. A, B and C of one chain and one curve from another flask, for exr:req-which-is-b."""

import math

from _f1_07 import A, B, C, FIELD, middle, top

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

F1, F2 = 0.20, 0.10
T = top(F1, F2)


def a(t):
    return 100 * math.exp(-F1 * t)


def b(t):
    return 100 * middle(t, F1, F2)


def other(t):
    return 100 * (1 - math.exp(-0.06 * t))


assert [round(v) for v in (a(T), b(T), 100 - a(T) - b(T), a(T) + b(T) + other(T))] == [25, 50, 25, 109] and round(T, 1) == 6.9


@figure("f1-07-prob-curves", size=(FULL, 3.4), kind="graph",
        alt="Four curves in percent of the start against the time from 0 to 30 minutes, with a grid. Curve 1 falls from 100 to 50 in 3.5 minutes. Curve 2 begins at zero, has its top of 50 at 7 minutes "
            "and falls. Curve 3 begins at zero and rises at once, less and less steeply, to 83. Curve 4 begins flat at zero, then rises to 90.")
def prob_curves(c):
    f = ph.Frame(c, (0, 30), (0, 100), box=(0, 0, 18.4, 8.0))
    for t in range(1, 31):
        c.segment(f(t, 0), f(t, 100), color=tint("#5B6470", 0.45 if t % 5 == 0 else 0.8), width=0.5)
    for y in range(10, 101, 10):
        c.segment(f(0, y), f(30, y), color=tint("#5B6470", 0.45 if y % 50 == 0 else 0.8), width=0.5)
    f.axes("t", "", "min", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 25, 50, 75, 100), over=0.3)
    for fn, col in ((a, A), (b, B), (other, FIELD), (lambda t: 100 - a(t) - b(t), C)):
        c.curve(f.fn(fn), color=col, width=1.9)
    for t, y, s, col in ((1.6, 86, "1", A), (13.6, 43, "2", B), (3.2, 26, "3", FIELD), (24.6, 88, "4", C)):
        c.circle(f(t, y), 0.36, fill="white", color=col, width=1.2)
        c.text(f(t, y), s, pos="center", color=col)
    c.text((0, 8.8), r"\% of the start", pos="right", gap=0)
    c.view(-1.1, 19.6, -1.2, 9.2)
