"""F1, Chapter 9, fig:eig-fast-dies-first. Four starts in the plane of A and B; all end along the slow direction."""

import numpy as np

from _f1_09 import FAST, FIRST, OTHER, flask

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STARTS = ((100, 0), (100, 60), (60, 100), (40, 10))


@figure("f1-09-fast-dies-first", size=(WIDE, 3.2), kind="graph",
        alt="The plane with A to the right and B up. Four paths start at different places. Each first runs up to the left, along the fast "
            "direction, and then turns down along the axis of B to the point zero. Points on the paths mark every five minutes, and they get "
            "closer together near the end.")
def fast_dies_first(c):
    f = ph.Frame(c, (0, 110), (0, 110), box=(0, 0, 6.4, 6.4))
    for b in (60, 110, 160, 210):                      # lines of the fast direction (3, -4)
        q = [(a, b - 4 * a / 3) for a in np.linspace(0, 110, 111) if 0 <= b - 4 * a / 3 <= 110]
        c.path([f(*q[0]), f(*q[-1])], color="light", width=1.0)
    f.axes("", "", xticks=(0, 50, 100), yticks=(0, 50, 100), over=0.2)
    for s in STARTS:
        t = np.linspace(0, 120, 961)
        c.path([f(*flask(u, (*s, 0))[:2]) for u in t], color=FIRST, width=1.6)
        c.points([f(*flask(u, (*s, 0))[:2]) for u in range(0, 121, 5)], color=FIRST, r=2.0)
        c.circle(f(*s), 0.13, color=FIRST, fill="white", width=1.4)
    c.arrow(f(-9, 60), f(-9, 24), color=OTHER, width=2.2)
    c.text((-0.75, 2.4), "slow", pos="left", gap=0, color=OTHER)
    a, b = np.array(f(103, 72)), np.array(f(103 - 24, 72 + 32))
    c.arrow(a, b, color=FAST, width=2.2)
    c.text((a + b) / 2 + (0.15, 0.15), "fast", pos="right", gap=0, color=FAST)
    c.text((6.9, 0), "A", pos="right", gap=0)
    c.text((0, 6.95), "B", pos="center", gap=0)
    c.view(-2.0, 7.4, -0.75, 7.2)
