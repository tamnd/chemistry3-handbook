"""F1, Chapter 7, fig:req-chain. A, B and C of a chain, with the top of B. The moving twin is interactive/chain-of-two."""

import math

from _f1_07 import A, B, C, P1, P2, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = top(P1, P2)
AT = (100 * math.exp(-P1 * TOP), 100 * middle(TOP, P1, P2))
assert [round(v) for v in (*AT, 100 - sum(AT))] == [44, 30, 26]


@figure("f1-07-chain", size=(FULL, 3.0), kind="graph",
        alt="Percent of the start over 40 minutes. A falls from 100 like an exponential. B rises from zero to 30 percent at 8.1 minutes and falls. "
            "C begins flat and climbs toward 100. At the top of B, 44 percent are still A.")
def chain(c):
    f = ph.Frame(c, (0, 40), (0, 105), box=(0, 0, 16.4, 7.4))
    f.axes("t", "", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 25, 50, 75, 100), over=0.3)
    c.text((0.4, 7.9), "percent of the start", pos="right", gap=0)
    c.segment(f(TOP, 0), f(TOP, 88), color="muted", width=0.9, dash="dashed")
    c.curve(f.fn(lambda t: 100 * math.exp(-P1 * t)), color=A, width=1.8)
    c.curve(f.fn(lambda t: 100 * middle(t, P1, P2)), color=B, width=1.8)
    c.curve(f.fn(lambda t: 100 * (1 - math.exp(-P1 * t) - middle(t, P1, P2))), color=C, width=1.8)
    for y, colour in zip(AT, (A, B)):
        c.points([f(TOP, y)], color=colour, r=3)
    c.text(f(3.2, 82), "A", pos="right", gap=0, color=A)
    c.text(f(14.5, 31), "B", pos="right", gap=0, color=B)
    c.text(f(25, 72), "C", pos="right", gap=0, color=C)
    c.text(f(8.8, 92), "top of B at 8.1 min: 44 A, 30 B, 26 C", pos="right", gap=0)
    c.view(-1.1, 19.4, -0.9, 8.4)
