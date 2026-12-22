"""F1, Chapter 9, fig:eig-lab-setup. The home lab: the string between two chairs from the front, with its measures, and one bag from the side."""

import math

import numpy as np

from _f1_09 import FIRST, SECOND

from chb.figlib import FULL, figure


def bag(c, q, k):
    c.region([(q[0] - 0.17, q[1] + 0.12), (q[0] + 0.17, q[1] + 0.12), (q[0] + 0.24, q[1] - 0.24), (q[0] - 0.24, q[1] - 0.24)], color=k, k=0.3)
    c.path([(q[0] - 0.17, q[1] + 0.12), (q[0] + 0.17, q[1] + 0.12), (q[0] + 0.24, q[1] - 0.24), (q[0] - 0.24, q[1] - 0.24)], closed=True, color=k, width=1.2)


def chair(c, x, s):
    """A chair from the side with its back at x; s = 1 puts the seat to the left. Two books lie on the seat."""
    c.path([(x, 0), (x, 3.75)], color="ink", width=2.0)
    c.path([(x, 1.7), (x - 1.1 * s, 1.7), (x - 1.1 * s, 0)], color="ink", width=2.0)
    for i, w in enumerate((0.8, 0.7)):
        y = 1.8 + 0.2 * i
        c.path([(x - (0.15 + w) * s, y), (x - 0.15 * s, y), (x - 0.15 * s, y + 0.18), (x - (0.15 + w) * s, y + 0.18)], closed=True, color="muted", fill="light", width=0.7)


@figure("f1-09-lab-setup", size=(FULL, 2.7), panels=2, kind="apparatus",
        alt="Left, from the front: two chairs with books on their seats stand 1.2 metres apart, back to back. A string goes from one back to "
            "the other and hangs 10 centimetres lower in the middle, where two threads of 50 centimetres are tied 20 centimetres apart. A small "
            "bag hangs on each thread. Right, from the side: the thread swings across the string, 8 centimetres to each side.")
def lab_setup(front, side):
    c = front
    chair(c, 0, 1)
    chair(c, 6.0, -1)
    a, b = (2.4, 3.0), (3.6, 3.0)
    c.path([(0, 3.5), a, b, (6.0, 3.5)], color="muted", width=1.4)
    for p, k in ((a, FIRST), (b, SECOND)):
        c.path([p, (p[0], p[1] - 2.3)], color="ink", width=0.8)
        bag(c, (p[0], p[1] - 2.42), k)
    c.path([(0, 3.5), (6.0, 3.5)], color="muted", width=0.6, dash="dotted")
    c.path([(0.05, 4.05), (5.95, 4.05)], color="ink", width=0.7, arrow="<->")
    c.text((3.0, 4.3), "1.2 m", pos="center", gap=0)
    c.path([a, (3.6, 3.0)], color="muted", width=1.4)
    c.text((3.0, 2.72), "20 cm", pos="center", gap=0)
    c.path([(2.4, 3.03), (2.4, 3.47)], color="ink", width=0.7, arrow="<->")
    c.text((2.55, 3.25), "10 cm", pos="right", gap=0)
    c.text((3.75, 1.75), "50 cm", pos="right", gap=0)
    c.view(-1.3, 7.3, -0.1, 4.55)
    c.caption = "from the front"
    c = side
    top, s = (0, 3.0), 2.42
    for w, k in ((0.33, FIRST), (-0.33, "muted"), (0, "muted")):
        q = np.array(top) + s * np.array((math.sin(w), -math.cos(w)))
        c.path([top, tuple(q)], color="ink" if k == FIRST else "light", width=0.9)
        if k == FIRST:
            bag(c, q, k)
        else:
            c.circle(tuple(q), 0.2, color="muted", width=0.6, dash="dotted")
    c.circle((0, 3.5), 0.09, color="ink", fill="ink")
    c.path([(0, 3.5), top], color="muted", width=1.4)
    c.path([(0.02, 0.08), (0.78, 0.08)], color="ink", width=0.7, arrow="<->")
    c.text((1.0, 0.08), "8 cm", pos="right", gap=0)
    c.text((0.2, 3.5), "string", pos="right", gap=0, color="muted")
    c.text((1.35, 1.0), "to you", pos="right", gap=0)
    c.text((-0.95, 1.0), "away", pos="left", gap=0)
    c.view(-2.4, 2.9, -0.1, 4.55)
    c.caption = "from the side"
