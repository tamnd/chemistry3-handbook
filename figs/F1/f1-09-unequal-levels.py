"""F1, Chapter 9, fig:eig-unequal-levels. The two levels against the gap; without a coupling they cross, with one they do not."""

import numpy as np

from _f1_09 import FIRST, KEEP, OTHER, SECOND
from _f1_09b import levels

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-09-unequal-levels", size=(FULL, 2.8), kind="graph",
        alt="Energy against the gap from minus 6 to 6 couplings. Two dashed lines, one for each orbital, cross at the gap zero. Two full curves "
            "follow them far outside and stay 2 couplings apart in the middle. Small bars on the lower curve show that it "
            "belongs to orbital 2 on the left, to both in the middle and to orbital 1 on the right.")
def unequal_levels(c):
    f = ph.Frame(c, (-6, 6), (-3.6, 3.6), box=(0, 0, 10.4, 5.2))
    f.axes("", "", xticks=(-6, -4, -2, 0, 2, 4, 6), yticks=(-3, -2, -1, 0, 1, 2, 3), over=0.2)
    c.path([f(-6, 3), f(6, -3)], color=FIRST, width=1.2, dash="dashed")
    c.path([f(-6, -3), f(6, 3)], color=SECOND, width=1.2, dash="dashed")
    g = np.linspace(-6, 6, 241)
    e = np.array([levels(-x / 2, x / 2, 1) for x in g])
    c.path([f(a, b) for a, b in zip(g, e[:, 0], strict=True)], color=KEEP, width=2.2)
    c.path([f(a, b) for a, b in zip(g, e[:, 1], strict=True)], color=OTHER, width=2.2)
    for x in (-5, -2, 0, 2, 5):
        low, _, s = levels(-x / 2, x / 2, 1)
        p = f(x, low)
        a, y, w = p[0] - 0.5, p[1] - 0.42, s
        c.path([(a, y), (a + w, y), (a + w, y + 0.2), (a, y + 0.2)], closed=True, color=FIRST, fill=FIRST, width=0.4)
        c.path([(a + w, y), (a + 1, y), (a + 1, y + 0.2), (a + w, y + 0.2)], closed=True, color=SECOND, fill=SECOND, width=0.4)
    c.text((10.6, f(0, 3.3)[1]), "upper level", pos="right", gap=0, color=OTHER)
    c.text((10.6, f(0, 2.7)[1]), "orbital 2", pos="right", gap=0, color=SECOND)
    c.text((10.6, f(0, -2.7)[1]), "orbital 1", pos="right", gap=0, color=FIRST)
    c.text((10.6, f(0, -3.3)[1]), "lower level", pos="right", gap=0, color=KEEP)
    c.text((5.2, -0.85), "gap between the orbitals, in units of the coupling", pos="center", gap=0)
    c.text((0.2, 5.6), "energy", pos="right", gap=0)
    c.view(-0.8, 13.0, -1.1, 5.8)
