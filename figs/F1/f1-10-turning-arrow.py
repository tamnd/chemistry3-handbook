"""F1, Chapter 10, fig:wav-turning-arrow. A turning arrow and its two shadows."""

import math

import numpy as np

from _f1_10 import FIRST, HEAVY, SECOND

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-10-turning-arrow", size=(FULL, 2.7), kind="graph",
        alt="Left: a circle with an arrow at 60 degrees and a pale arrow at 300 degrees. Both have the same shadow, one half, on the level "
            "axis. Right: the cosine and the dashed sine against the angle from 0 to 360 degrees. At 60 and at 300 degrees the cosine is 0.5, "
            "and the sine is 0.87 at one and minus 0.87 at the other.")
def turning_arrow(c):
    r, o = 2.0, np.array([2.4, 2.4])
    c.circle(tuple(o), r, color="muted", width=0.7)
    c.path([o - (r + 0.3, 0), o + (r + 0.4, 0)], width=0.6, arrow="->")
    c.path([o - (0, r + 0.3), o + (0, r + 0.4)], width=0.6, arrow="->")
    tip, low = (o + r * np.array([math.cos(a), math.sin(a)]) for a in (math.pi / 3, -math.pi / 3))
    c.arrow(o, low, color="muted", width=1.2, dash="dashed")
    c.arrow(o, tip, width=HEAVY)
    c.segment(tip, low, color="muted", width=0.5)
    c.segment(tip, (o[0], tip[1]), color="muted", width=0.5)
    c.segment(o, (tip[0], o[1]), color=FIRST, width=3)
    c.segment(o, (o[0], tip[1]), color=SECOND, width=3)
    c.path([o + 0.62 * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0.05, math.pi / 3 - 0.05, 20)], width=0.7, arrow="->")
    c.text(o + (0.72, 0.36), "60°", pos="right", gap=1)
    c.text(o + (r * 0.5, 0), "0.50", pos="below left", gap=3, color=FIRST)
    c.text((o[0], tip[1]), "0.87", pos="left", gap=3, color=SECOND)
    f = ph.Frame(c, (0, 360), (-1, 1), box=(6.6, 0.4, 13.8, 4.4))
    f.axes("θ", "", "", "", xticks=(0, 60, 180, 300, 360), xticklabels=("0", "60°", "", "300°", ""), yticks=(-1, 0, 1), xat=0)
    c.text(f(180, 0), "180°", pos="above right", gap=2)
    c.text(f(360, 0), "360°", pos="above left", gap=2)
    c.curve(f.fn(lambda a: math.cos(math.radians(a))), color=FIRST, width=1.5)
    c.curve(f.fn(lambda a: math.sin(math.radians(a))), color=SECOND, width=1.5, dash="dashed")
    for a in (60, 300):
        c.segment(f(a, -1), f(a, 1), color="muted", width=0.5)
        c.point(f(a, 0.5), color=FIRST, r=2.6)
        c.point(f(a, math.sin(math.radians(a))), color=SECOND, r=2.6)
    c.text(f(18, 1), "cosine", pos="above right", gap=2, color=FIRST)
    c.text(f(110, 0.95), "sine", pos="above right", gap=2, color=SECOND)
    c.view(-0.1, 14.7, -0.1, 5.1)
