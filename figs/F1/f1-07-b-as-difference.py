"""F1, Chapter 7, fig:req-b-as-difference. B is the gap between two exponentials, times a constant."""

import math

from _f1_07 import A, B, FIELD, P1, P2, START, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = top(P1, P2)
GAP = math.exp(-P1 * TOP) - math.exp(-P2 * TOP)
assert abs(START * P1 / (P2 - P1) - 128) < 1e-9 and abs(128 * GAP - START * middle(TOP, P1, P2)) < 1e-9 and round(GAP, 3) == 0.148


@figure("f1-07-b-as-difference", size=(FULL, 2.8), kind="graph",
        alt="Left: two falling exponentials from 1, for 0.10 and 0.15 per minute, over 40 minutes, with the field between them in grey. It is "
            "widest at 8.1 minutes, 0.148. Right: this difference times 128, a curve that rises to 19.0 at 8.1 minutes and falls.")
def b_as_difference(c):
    f = ph.Frame(c, (0, 40), (0, 1.05), box=(0, 0, 8.6, 6.4))
    slow, fast = (lambda t: math.exp(-P1 * t)), (lambda t: math.exp(-P2 * t))
    ts = [0.5 * i for i in range(81)]
    c.polygon([f(t, slow(t)) for t in ts] + [f(t, fast(t)) for t in reversed(ts)], fill="#D9D9D9", color="none", width=0)
    f.axes("t", "", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.5, 1), yticklabels=("0", "0.5", "1"), over=0.3)
    c.curve(f.fn(slow), color=A, width=1.6)
    c.curve(f.fn(fast), color=FIELD, width=1.6)
    c.segment(f(TOP, fast(TOP)), f(TOP, slow(TOP)), color=B, width=2.2)
    c.label(f(14.5, 0.62), r"\mathrm{e}^{-k_1t}", pos="center", color=A)
    c.label(f(4.2, 0.30), r"\mathrm{e}^{-k_2t}", pos="center", color=FIELD)
    g = ph.Frame(c, (0, 40), (0, 21), box=(11.4, 0, 19.2, 6.4))
    g.axes("t", "", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 5, 10, 15, 20), over=0.3)
    c.helper(g(TOP, 0), g(TOP, START * middle(TOP, P1, P2)))
    c.curve(g.fn(lambda t: START * middle(t, P1, P2)), color=B, width=1.8)
    c.points([g(TOP, START * middle(TOP, P1, P2))], color=B, r=3)
    c.text(g(10.5, 19.6), "B: the gap, times 128", pos="right", gap=0, color=B)
    c.view(-0.9, 20.9, -0.9, 7.1)
