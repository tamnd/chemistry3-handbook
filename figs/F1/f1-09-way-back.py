"""F1, Chapter 9, fig:eig-way-back. The chain with an arrow back from B to A, and what A and B do."""

import numpy as np

from _f1_09 import FIRST, OTHER, SECOND, THIRD, way_back

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-09-way-back", size=(FULL, 2.4), kind="graph",
        alt="Left: boxes A, B and C, with an arrow of 0.20 from A to B, one of 0.10 back, and one of 0.050 from B to C. Right: A falls from "
            "100. B climbs to 49 in 8 minutes and falls to 11 after 60 minutes. After about 10 minutes B lies on a dashed line that starts at 70 "
            "and is halved every 22 minutes.")
def way_back_figure(c):
    for x, s, k in ((0, "A", FIRST), (2.6, "B", SECOND), (5.2, "C", THIRD)):
        c.rounded_rect(x - 0.45, 1.85, x + 0.45, 2.75, 0.12, color=k, width=1.4)
        c.text((x, 2.3), s, pos="center", gap=0, color=k)
    c.arrow((0.6, 2.48), (2.0, 2.48), color=FIRST, width=1.8)
    c.arrow((2.0, 2.12), (0.6, 2.12), color=SECOND, width=1.4)
    c.arrow((3.2, 2.3), (4.6, 2.3), color=SECOND, width=1.1)
    for p, w, k in (((1.3, 2.85), "0.20", FIRST), ((1.3, 1.75), "0.10", SECOND), ((3.9, 2.65), "0.050", SECOND)):
        c.text(p, w, pos="center", gap=0, color=k)
    c.text((2.6, 0.95), "eigenvalues: −0.031, −0.319", pos="center", gap=0, color=OTHER)
    c.text((2.6, 0.45), "(all numbers per minute)", pos="center", gap=0, color="muted")
    f = ph.Frame(c, (0, 62), (0, 105), box=(7.4, 0, 13.6, 4.2))
    f.axes("", "", xticks=(0, 20, 40, 60), yticks=(0, 50, 100), over=0.2)
    t = np.linspace(0, 61, 245)
    y = np.array([way_back(s) for s in t])
    c.path([f(a, b) for a, b in zip(t, y[:, 2], strict=True)], color=OTHER, width=1.3, dash="dashed")
    c.path([f(a, b) for a, b in zip(t, y[:, 0], strict=True)], color=FIRST, width=1.8)
    c.path([f(a, b) for a, b in zip(t, y[:, 1], strict=True)], color=SECOND, width=1.8)
    c.text(f(5, 88), "A", pos="right", gap=0, color=FIRST)
    c.text(f(21, 46), "B", pos="right", gap=0, color=SECOND)
    c.text(f(12, 70), "slow part of B", pos="right", gap=0, color=OTHER)
    c.text((10.5, -0.85), "time (min)", pos="center", gap=0)
    c.view(-0.6, 14.1, -1.1, 4.7)


assert round(max(way_back(s)[1] for s in np.linspace(0, 30, 3001)), 1) == 48.7 and round(way_back(0)[2]) == 70
