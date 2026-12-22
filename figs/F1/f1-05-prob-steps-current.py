"""F1, Chapter 5, fig:are-prob-steps-current. A current in four steps, one of them below zero."""

from _f1_05 import CURVE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STEPS = ((0, 10, 0.6), (10, 30, 0.2), (30, 40, 0.0), (40, 50, -0.3))     # min, min, A


@figure("f1-05-prob-steps-current", size=(WIDE, 2.6), kind="graph",
        alt="The current of a cell against the time in minutes, in steps. From 0 to 10 minutes it is 0.6 ampere, from 10 to 30 minutes "
            "0.2 ampere, from 30 to 40 minutes zero, and from 40 to 50 minutes minus 0.3 ampere.")
def prob_steps_current(c):
    assert abs(sum((b - a) * 60 * i for a, b, i in STEPS) - 420) < 1e-9
    f = ph.Frame(c, (0, 52), (-0.4, 0.7), box=(0, 0, 11.6, 5.6))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(-0.4, -0.2, 0, 0.2, 0.4, 0.6), over=0.3)
    c.segment(f(0, 0), f(52, 0), color="muted", width=0.9)
    for (a, b, i), nxt in zip(STEPS, (*STEPS[1:], None), strict=True):
        c.segment(f(a, i), f(b, i), color=CURVE, width=2.0)
        if nxt:
            c.segment(f(b, i), f(b, nxt[2]), color=CURVE, width=1.0, dash="dashed")
    c.text((0.1, 6.3), "current (A)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (min)", pos="left", gap=0)
