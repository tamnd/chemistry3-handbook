"""F1, Chapter 7, fig:req-empty-at-the-top. A common drawing beside the curves: the top of B is not where A is empty."""

import math

from _f1_07 import A, B, C, P1, P2, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = top(P1, P2)
assert round(100 * math.exp(-P1 * T)) == 44 and round(100 * middle(T, P1, P2)) == 30
assert 100 * math.exp(-P1 * 40) < 2 and round(100 * middle(40, P1, P2)) == 3


@figure("f1-07-empty-at-the-top", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of the amounts of A and B in percent of the start against the time in minutes. Left, crossed out: A falls in a straight line to zero at 15 minutes and B has "
            "its top at that place. Right: A falls as an exponential, and B has its top of 30 percent at 8.1 minutes, while A still has 44 percent.")
def empty_at_the_top(c):
    f = ph.Frame(c, (0, 30), (0, 100), box=(0, 0, 7.9, 6.0))
    f.axes("t", "", "min", "", xticks=(0, 10, 20, 30), yticks=(0, 50, 100), over=0.3)
    c.path([f(0, 100), f(15, 0)], color=A, width=1.8)
    c.path([f(0, 0), f(4, 33), f(9, 66), f(13, 80), f(15, 82), f(17, 80), f(21, 64), f(26, 38), f(30, 22)], color=B, width=1.8, smooth=True)
    c.segment(f(15, 0), f(15, 82), color="muted", width=0.9, dash="dashed")
    c.points([f(15, 82), f(15, 0)], color=B, r=2.6)
    c.text(f(2.2, 97), "A", pos="right", gap=0, color=A)
    c.text(f(24.5, 55), "B", pos="right", gap=0, color=B)
    c.text((3.95, 7.5), "a common drawing", pos="center")
    c.segment((7.0, 5.1), (7.7, 5.8), color=B, width=1.8)
    c.segment((7.0, 5.8), (7.7, 5.1), color=B, width=1.8)
    g = ph.Frame(c, (0, 30), (0, 100), box=(11.7, 0, 19.6, 6.0))
    g.axes("t", "", "min", "", xticks=(0, 10, 20, 30), yticks=(0, 50, 100), over=0.3)
    c.curve(g.fn(lambda t: 100 * math.exp(-P1 * t)), color=A, width=1.8)
    c.curve(g.fn(lambda t: 100 * middle(t, P1, P2)), color=B, width=1.8)
    a = 100 * math.exp(-P1 * T)
    c.segment(g(T, 0), g(T, a), color="muted", width=0.9, dash="dashed")
    c.points([g(T, a)], color=A, r=2.8)
    c.points([g(T, 100 * middle(T, P1, P2))], color=B, r=2.8)
    c.text(g(T + 1, a + 4), r"44\,\% of A are left", pos="right", gap=0, color=A)
    c.text(g(2.2, 97), "A", pos="right", gap=0, color=A)
    c.text(g(21, 25), "B", pos="right", gap=0, color=B)
    c.text((15.65, 7.5), "the curves", pos="center")
    c.text((0, 6.7), r"\% of the start", pos="right", gap=0, size="footnotesize")
    c.text((11.7, 6.7), r"\% of the start", pos="right", gap=0, size="footnotesize")
    c.view(-1.1, 21.2, -1.2, 7.9)
