"""F1, Chapter 9, fig:eig-walk. Two glasses of glucose in the plane of alpha and beta, quarter by quarter."""

import numpy as np

from _f1_09 import FIRST, KEEP, REST, SECOND, walk

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-09-walk", size=(FULL, 2.9), panels=2, kind="graph",
        alt="Left: a square graph with alpha to the right and beta up. Points from 100, 0 climb to the left along a line: 80, 20, then 66, "
            "34, then 57, 43, with smaller and smaller steps. Points from 0, 100 come down the same line. Both stop near 35.5, 64.5, "
            "where a green arrow from zero ends. Right: the share of alpha against the time for both glasses, meeting at 35.5 percent.")
def the_walk(left, right):
    u = 0.036
    left.fixed = 1.0
    left.grid(0, 100 * u, 0, 100 * u, step=20 * u, color="light")
    for v in (0, 50, 100):
        left.text((v * u, 0), str(v), pos="below", gap=4, tick=True)
        left.text((0, v * u), str(v), pos="left", gap=4, tick=True)
    left.text((75 * u, 0), "α", pos="below", gap=5)
    left.text((0, 75 * u), "β", pos="left", gap=7)
    left.segment((100 * u, 0), (0, 100 * u), color="muted", width=0.7, dash="dashed")
    left.arrow((0, 0), 100 * REST * u, color=KEEP, width=2.2)
    left.text(50 * REST * u, "stays", pos="right", gap=6, color=KEEP)
    for start, colour in (((100, 0), FIRST), ((0, 100), SECOND)):
        for p in walk(start, 6):
            left.point(p * u, color=colour, r=2.4)
    left.view(-0.6, 4.4, -0.55, 3.75)
    left.caption = "in the plane"
    f = ph.Frame(right, (0, 120), (0, 100), box=(0, 0, 4.0, 3.6))
    f.axes("", "", xticks=(0, 30, 60, 90, 120), yticks=(0, 50, 100), over=0.2)
    right.path([f(0, 100 * REST[0]), f(120, 100 * REST[0])], color=KEEP, width=1.0, dash="dashed")
    for start, colour, words, y in (((100, 0), FIRST, "from pure α", 84), ((0, 100), SECOND, "from pure β", 9)):
        w = walk(start, 8)
        right.path([f(15 * k, p[0]) for k, p in enumerate(w)], color=colour, width=0.9)
        for k, p in enumerate(w):
            right.point(f(15 * k, p[0]), color=colour, r=2.4)
        right.text(f(24, y), words, pos="right", gap=0, color=colour)
    right.text(f(120, 100), "α (\\%)", pos="left", gap=0)
    right.text(f(60, 0), "time (min)", pos="below", gap=17)
    right.fixed = 1.0
    right.view(-0.75, 4.45, -0.85, 3.95)
    right.caption = "against the time"


assert np.isclose(REST.sum(), 1)
