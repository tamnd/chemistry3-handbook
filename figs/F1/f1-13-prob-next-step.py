"""F1, Chapter 13, fig:num-prob-next-step. Squared paper with the first step of a decay, for the reader to go on."""

from _f1_13 import PLUS

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

K, STEP = 0.25, 2.0                                    # per minute, minutes: a step takes away one half
assert 8 * (1 - K * STEP) == 4 and 8 * (1 - K * 5) == -2


@figure("f1-13-prob-next-step", size=(WIDE, 3.2), kind="graph",
        alt="Squared paper with the time from 0 to 10 minutes and the concentration from -2 to 8 mmol/L. A straight piece goes from the point 0 and 8 to the point 2 and 4. Nothing else is drawn.")
def next_step(c):
    f = ph.Frame(c, (0, 10), (-2, 8), box=(0, 0, 10, 10))
    for k in range(11):
        c.path([f(k, -2), f(k, 8)], width=0.35, color=tint("muted", 0.6))
        c.path([f(0, k - 2), f(10, k - 2)], width=0.35, color=tint("muted", 0.6))
    f.axes("t", "c", "min", "mmol/L", xticks=(0, 2, 4, 6, 8, 10), yticks=(-2, 0, 2, 4, 6, 8), over=0.2)
    c.path([f(0, 0), f(10, 0)], width=0.9)
    c.path([f(0, 8), f(2, 4)], color=PLUS, width=1.8)
    c.points([f(0, 8), f(2, 4)], color=PLUS, r=3)
    c.text(f(1.2, 6.1), "the first step", pos="right", gap=6, color=PLUS)
    c.view(-1.8, 11.8, -1.2, 11.0)
