"""F1, Chapter 7, fig:req-flat-top. Gain and loss of B above, B below; the top of B is where gain and loss are equal."""

import math

from _f1_07 import A, B, FIELD, P1, P2, START, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = top(P1, P2)


def gain(t):
    return P1 * START * math.exp(-P1 * t)


def loss(t):
    return P2 * START * middle(t, P1, P2)


assert abs(gain(TOP) - loss(TOP)) < 1e-12 and round(gain(TOP), 1) == 2.8


@figure("f1-07-flat-top", size=(FULL, 3.6), kind="graph",
        alt="Upper graph: the gain of B falls from 6.4 molecules per minute, the loss rises from zero, and the two cross at 8.1 minutes at 2.8. "
            "Lower graph: B rises to 19.0 at the same time and falls afterwards.")
def flat_top(c):
    g = ph.Frame(c, (0, 30), (0, 7), box=(0, 5.2, 13.6, 9.6))
    g.axes("", "", "", "", xticks=(0, 10, 20, 30), xticklabels=("", "", "", ""), yticks=(0, 2, 4, 6), over=0.25)
    f = ph.Frame(c, (0, 30), (0, 22), box=(0, 0, 13.6, 4.2))
    f.axes("t", "", "min", "", xticks=(0, 10, 20, 30), yticks=(0, 10, 20), over=0.25)
    c.segment(f(TOP, 0), g(TOP, 6.6), color="muted", width=0.9, dash="dashed")
    c.curve(g.fn(gain), color=A, width=1.7)
    c.curve(g.fn(loss), color=FIELD, width=1.7)
    c.curve(f.fn(lambda t: START * middle(t, P1, P2)), color=B, width=1.8)
    c.points([g(TOP, gain(TOP))], color="ink", r=3)
    c.points([f(TOP, START * middle(TOP, P1, P2))], color=B, r=3)
    c.text(g(2.6, 5.6), "gain", pos="right", gap=0, color=A)
    c.text(g(2.2, 0.75), "loss", pos="right", gap=0, color=FIELD)
    c.text(f(14.5, 18.5), "B", pos="right", gap=0, color=B)
    c.text((14.4, 8.4), "per minute: gain and", pos="right", gap=0)
    c.text((14.4, 7.7), "loss of B", pos="right", gap=0)
    c.text((14.4, 6.3), "They cross at 2.8", pos="right", gap=0, color="muted")
    c.text((14.4, 2.8), "molecules of B", pos="right", gap=0)
    c.text((14.4, 1.4), "Top: 19.0 at 8.1 min", pos="right", gap=0, color="muted")
    c.view(-0.9, 20.6, -0.9, 9.9)
