"""S14, Chapter 6, fig:shp-cross-against-tetrahedron. Four groups in a plane and in space, with the angle to the nearest neighbour."""

import math

from _s14 import page
from _s14_06 import SHARED, shape

from chb.figlib import WIDE, domains, figure, models, tint


@figure("s14-06-cross-against-tetrahedron", size=(WIDE, 1.95), kind="molecule-3d",
        alt="Left, four balls X round a ball A in a flat cross that lies in a pale disc, with 90 degrees between neighbours and empty room "
            "above and below. Right, four balls X round A in the four directions of a tetrahedron, with 109.5 degrees.")
def cross_tetra(c):
    page(c, WIDE, 1.95)
    flat = [(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1)]
    view = {"turn": 28.0, "tilt": 30.0, "at": (2.75, 2.6), "scale": 0.95}
    c.path([models._place((1.75 * math.cos(t / 30 * math.pi), 0, 1.75 * math.sin(t / 30 * math.pi)), **view)[0] for t in range(60)], closed=True,
           fill=tint(SHARED, 0.88), color=SHARED, width=0.6)
    shape(c, 4, places=flat, bond=1.4, marks=[(1, 2, r"90^\circ", 0.75)], **view)
    c.text((2.75, 4.45), "empty room", size="footnotesize", color="mutedtext")
    c.text((2.75, 1.1), "empty room", size="footnotesize", color="mutedtext")
    shape(c, 4, places=domains.directions(4)[0], bond=1.4, turn=25, tilt=10, at=(8.0, 2.45), scale=0.95, marks=[(1, 4, r"109.5^\circ", 0.7)])
    c.text((2.75, 0.4), "in a plane: 90°", size="small")
    c.text((8.0, 0.4), "in space: 109.5°", size="small")
    c.segment((5.4, 0.3), (5.4, 4.6), color="light", width=0.8)
