"""F1, Chapter 10, fig:wav-which-way. The two shadows of arrows that turn with +422 and with -422 Hz."""

import math

import numpy as np

from _f1_10 import CH2, FIRST, HEAVY, SECOND, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-10-which-way", size=(FULL, 2.8), kind="graph",
        alt="Two graphs against the time from 0 to 5 ms. In both the solid curve, the first shadow, is the same cosine. Left the dashed second "
            "shadow starts upward, right it starts downward. Above each graph a small arrow turns, left against the clock and right with the "
            "clock.")
def which_way(c):
    for x0, nu, words in ((0, -CH2, "+422 Hz"), (8.1, CH2, "−422 Hz")):
        f = ph.Frame(c, (0, 5), (-1, 1), box=(x0, 0, x0 + 6.0, 3.0))
        f.axes("t", "", "ms", "", xticks=range(6), yticks=(-1, 0, 1))
        c.curve(f.fn(lambda t, n=nu: math.cos(TURN * n * t / 1000), n=300), color=FIRST, width=1.5)
        c.curve(f.fn(lambda t, n=nu: math.sin(TURN * n * t / 1000), n=300), color=SECOND, width=1.5, dash="dashed")
        o, s = np.array([x0 + 2.0, 4.35]), 1 if nu > 0 else -1
        c.circle(tuple(o), 0.6, color="muted", width=0.6)
        c.arrow(o, o + 0.6 * np.array([math.cos(0.6), s * math.sin(0.6)]), width=HEAVY)
        c.path([o + 0.8 * np.array([math.cos(a), s * math.sin(a)]) for a in np.linspace(0.8, 2.3, 24)], width=0.8, arrow="->")
        c.text(o + (1.1, 0), words, pos="right", gap=2)
    c.view(-0.5, 15.2, -0.6, 5.3)
