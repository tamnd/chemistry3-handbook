"""F1, Chapter 7, fig:req-one-curve. Solutions of a first-order equation never meet; a crossing would ask for two slopes."""

import math

from _f1_07 import A, B, C, K2

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-07-one-curve", size=(FULL, 2.8), kind="graph",
        alt="Left: three falling curves from 100, 60 and 25 over 24 hours that come close to each other and never meet. Right, crossed out: "
            "two curves that cross. At the crossing point two short lines with different slopes stand at one height.")
def one_curve(c):
    f = ph.Frame(c, (0, 24), (0, 110), box=(0, 0, 9.0, 6.6))
    f.axes("t", "N", "h", "", xticks=(0, 6, 12, 18, 24), yticks=(0, 25, 60, 100), over=0.3)
    for start, colour in ((100, B), (60, A), (25, C)):
        c.curve(f.fn(lambda t, start=start: start * math.exp(-K2 * t)), color=colour, width=1.6)
        c.points([f(0, start)], color=colour, r=3)
    c.text(f(9, 92), "three real solutions", pos="right", gap=0)
    g = ph.Frame(c, (0, 24), (0, 110), box=(11.4, 0, 20.4, 6.6))
    g.axes("t", "N", "h", "", xticks=(0, 6, 12, 18, 24), yticks=(0, 60, 100), over=0.3)
    slow = math.log(100 / 60) / 9                      # the upper start falls faster, and the two cross at 9 h
    one, two = (lambda t: 100 * math.exp(-0.115 * t)), (lambda t: 60 * math.exp(-(0.115 - slow) * t))
    assert abs(one(9) - two(9)) < 1e-9
    c.curve(g.fn(one), color=B, width=1.4, dash="dashed")
    c.curve(g.fn(two), color=A, width=1.4, dash="dashed")
    for start, colour in ((100, B), (60, A)):
        c.points([g(0, start)], color=colour, r=3)
    c.points([g(9, one(9))], color="ink", r=3.4)
    c.helper(g(9.5, one(9) + 4), g(12.2, 62))
    c.text(g(12.4, 70), "one height,", pos="right", gap=0)
    c.text(g(12.4, 59), "two slopes?", pos="right", gap=0)
    c.text(g(9, 92), "cannot be", pos="right", gap=0, color="muted")
    c.view(-1.1, 21.2, -0.9, 7.5)
