"""F1, Chapter 10, fig:wav-two-tones-beat. Tones of 10 and 11 Hz and their sum."""

import math

from _f1_10 import FIRST, SECOND, SUM, TURN, span

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def both(t):
    return math.cos(TURN * 10 * t) + math.cos(TURN * 11 * t)


assert abs(both(0.5)) < 1e-9 and abs(both(1) - 2) < 1e-9
assert all(abs(both(t) - 2 * math.cos(math.pi * t) * math.cos(21 * math.pi * t)) < 1e-9 for t in (0.13, 0.4, 1.7))


@figure("f1-10-two-tones-beat", size=(FULL, 3.2), kind="graph",
        alt="Upper graph: two curves of the same height, 10 and 11 swings in one second. They start together, are against each other at "
            "0.5 s and together again at 1 s. Lower graph: the sum, with the height 2 at 0, 1 and 2 s and nothing at 0.5 and 1.5 s, "
            "inside a dashed envelope.")
def two_tones_beat(c):
    f = ph.Frame(c, (0, 2), (-1, 1), box=(0, 4.6, 13.4, 6.6))
    f.axes("", "s", "", "", xticks=(0, 0.5, 1, 1.5, 2), xticklabels=[""] * 5, yticks=(-1, 0, 1), xat=0)
    c.curve(f.fn(lambda t: math.cos(TURN * 10 * t), n=600), color=FIRST, width=1.1)
    c.curve(f.fn(lambda t: math.cos(TURN * 11 * t), n=600), color=SECOND, width=1.1, dash="dashed")
    c.text((13.3, 6.95), "10 Hz (solid) and 11 Hz (dashed)", pos="left", gap=0)
    g = ph.Frame(c, (0, 2), (-2, 2), box=(0, 0, 13.4, 3.4))
    g.axes("t", "s", "s", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(-2, 0, 2))
    c.curve(g.fn(both, n=800), color=SUM, width=1.3)
    for k in (1, -1):
        c.curve(g.fn(lambda t, k=k: 2 * k * abs(math.cos(math.pi * t)), n=400), color="muted", width=0.8, dash="dashed")
    span(c, g(1, 2.2), g(2, 2.2), "one beat, 1 s")
    c.text(g(0.06, 2.2), "their sum", pos="right", gap=6, color=SUM)
    c.view(-0.8, 14.5, -0.6, 7.2)
