"""F1, Chapter 9, fig:eig-modes-in-time. C as the sum of a part at rest, a slow part and a fast part."""

import numpy as np

from _f1_09 import FAST, KEEP, OTHER, THIRD, flask, parts

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-09-modes-in-time", size=(FULL, 2.7), kind="graph",
        alt="Four curves for C against the time from 0 to 60 minutes. A level line at 100 is the part at rest. The slow part starts at minus "
            "133 and comes up to minus 7. The fast part starts at 33 and is gone after 15 to 20 minutes. Their sum starts at zero, begins "
            "flat and climbs to 93.")
def modes_in_time(c):
    f = ph.Frame(c, (0, 60), (-140, 110), box=(0, 0, 10.2, 5.4))
    f.axes("", "", xticks=(0, 15, 30, 45, 60), yticks=(-100, -50, 0, 50, 100), over=0.2)
    c.path([f(0, 0), f(60, 0)], color="ink", width=0.8)
    t = np.linspace(0, 60, 241)
    p = np.array([[q[2] for q in parts(s)] for s in t])
    for y, k in zip(p.T, (FAST, OTHER, KEEP), strict=True):
        c.path([f(a, b) for a, b in zip(t, y, strict=True)], color=k, width=1.5, dash="dashed" if k == KEEP else None)
    c.path([f(s, flask(s)[2]) for s in t], color=THIRD, width=2.6)
    c.text((10.35, f(0, 104)[1]), "part at rest: 100", pos="right", gap=0, color=KEEP)
    c.text((10.35, f(0, 84)[1]), "C, the sum", pos="right", gap=0, color=THIRD)
    c.text((10.35, f(0, 9)[1]), "fast part", pos="right", gap=0, color=FAST)
    c.text((10.35, f(0, -11)[1]), "slow part", pos="right", gap=0, color=OTHER)
    c.text((5.1, -0.85), "time (min)", pos="center", gap=0)
    c.text((0.2, 5.75), "amount of C", pos="right", gap=0)
    c.view(-1.1, 13.7, -1.1, 6.0)


assert round(parts(15)[0][2] / parts(0)[0][2], 2) == 0.05 and round(flask(60)[2]) == 93 and round(parts(60)[1][2]) == -7
