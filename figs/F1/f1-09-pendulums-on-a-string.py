"""F1, Chapter 9, fig:eig-pendulums. Two pendulums on a slack string, seen from the side, at the start and half a minute later."""

import math

import numpy as np

from _f1_09 import FIRST, SECOND

from chb.figlib import FULL, figure

LONG, OUT = 1.75, 0.42


@figure("f1-09-pendulums-on-a-string", size=(FULL, 2.4), panels=2, kind="drawing",
        alt="Two drawings of a string that hangs loosely between the backs of two chairs, with two weights on equal threads. At the "
            "start the blue weight swings and the red one hangs still. After half a minute the blue one hangs still and the red one swings.")
def pendulums_on_a_string(*cs):
    hang = [(1.25, 2.32), (3.05, 2.32)]
    for c, which, words in zip(cs, (0, 1), ("at the start", "after half a minute"), strict=True):
        c.fixed = 1.0
        for x, s in ((0, 1), (4.4, -1)):
            c.path([(x, 0), (x, 2.75)], color="ink", width=2.0)
            c.path([(x, 1.2), (x - 0.7 * s, 1.2), (x - 0.7 * s, 0)], color="ink", width=2.0)
        c.path([(0, 2.6), hang[0], hang[1], (4.4, 2.6)], color="muted", width=1.1)
        for j, (p, colour) in enumerate(zip(hang, (FIRST, SECOND), strict=True)):
            a = OUT if j == which else 0
            for s in ((1, 0.45, -0.1) if a else (1,)):
                q = np.array(p) + LONG * np.array([math.sin(s * a), -math.cos(s * a)])
                c.path([p, q], color="ink" if s == 1 else "light", width=0.8)
                if s == 1:
                    c.circle(q, 0.17, color=colour, fill=colour)
                else:
                    c.circle(q, 0.17, color="muted", width=0.6, dash="dotted")
            if a:
                t = np.linspace(-0.25, 1.0, 30) * a
                c.path([np.array(p) + (LONG + 0.32) * np.array([math.sin(v), -math.cos(v)]) for v in t], color=colour, width=1.0, arrow="<->")
        c.view(-0.85, 5.25, -0.1, 2.95)
        c.caption = words
