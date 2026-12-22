"""F1, Chapter 8, fig:vec-turn-120. Ammonia from above, before and after a turn by 120 degrees."""

import math

import numpy as np
from _f1_08 import SUM, atom

from chb.figlib import FULL, elements, figure

H = [np.array(p) for p in ((-0.9377, 0.0), (0.4689, -0.8121), (0.4689, 0.8121))]
T = math.radians(120)
TABLE = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
AFTER = [TABLE @ p for p in H]
assert all(np.allclose(AFTER[k], H[(k + 1) % 3], atol=1e-3) for k in range(3))


@figure("f1-08-turn-120", size=(FULL, 2.3), panels=2, kind="molecule-3d",
        alt="Ammonia seen from above, with the nitrogen in the middle and the hydrogens 1, 2 and 3 around it. After the turn each hydrogen "
            "stands where the next one was. The outline is the same.")
def turn_120(left, right):
    k = 1.35
    for c, places in ((left, H), (right, AFTER)):
        c.fixed = 1.0
        for n, p in enumerate(places, 1):
            c.segment((0, 0), tuple(k * p), color="ink", width=2.2)
            elements.atom(c, tuple(k * p), "H", 0.27, "symbol")
            c.text(tuple(k * p), str(n), pos="left" if p[0] < 0 else "right", gap=11, color=SUM)
        atom(c, (0, 0), "N", 0.36)
        c.view(-2.2, 2.0, -1.6, 1.9)
        c.caption = "before" if c is left else "after 120° against the clock"
    arc = [(1.62 * math.cos(t), 1.62 * math.sin(t)) for t in np.radians(np.linspace(80, 160, 40))]
    left.path(arc, color=SUM, width=1.3, arrow="->")
