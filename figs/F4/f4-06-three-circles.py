"""F4, Chapter 6, fig:dep-three-circles. 2-Chlorobutane with a wedge, and three circles of which one shows it."""

import numpy as np
from _f4_06 import bond, clear, eye, group, page, spokes

from chb.figlib import FULL, figure

R = 0.45
# the front groups CH3, Cl, H with the clock from their first angle, and the back CH3 at twelve o'clock
CIRCLES = (("A", ("CH3", "Cl", "H"), 180), ("B", ("CH3", "H", "Cl"), 180), ("C", ("CH3", "Cl", "H"), 240))


@figure("f4-06-three-circles", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="2-Chlorobutane, C4H9Cl, as a zigzag with Cl on a full wedge that points up from carbon 2, and an eye at the left. Three "
            "circles with CH3 of the back carbon at twelve o'clock. A: front CH3 at six and Cl at ten. B: front CH3 at six and "
            "Cl at two. C: front CH3 at eight and Cl at twelve, one behind the other with CH3.")
def three_circles(c):
    page(c, FULL, 1.85, low=0.0)
    p = [np.array(v) for v in ((0.75, 2.1), (1.55, 2.6), (2.4, 2.1), (3.2, 2.6))]
    c.path(p, width=1.0)
    q = p[1] + (0, 0.95)
    bond(c, p[1], q - (0, clear(q, p[1], group(c, q, "Cl"))), "w")
    for k, d in enumerate(((0, -0.3), (0, -0.33), (0, -0.3), (0, 0.3))):
        c.text(p[k] + d, str(k + 1), color="mutedtext")
    eye(c, (0.75, 3.35), s=0.24)
    c.arrow((1.05, 3.2), (1.4, 2.85), color="muted")
    for (name, front, start), x in zip(CIRCLES, (5.6, 8.75, 11.85)):
        o = (x, 2.6)
        spokes(c, o, ("CH3", "H", "H"), 8 if name == "C" else 0, 1.05, inner=R)
        c.circle(o, R, width=1.0)
        spokes(c, o, front, start - (15 if name == "C" else 0), 1.05)
        c.text((x, 0.4), name)
