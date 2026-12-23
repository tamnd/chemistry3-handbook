"""S14, Chapter 6, fig:shp-lab-knot. How two pairs of balloons are joined."""

import math

import numpy as np
from _s14 import page
from _s14_06 import BALLOON, balloon, balloons

from chb.figlib import FULL, domains, figure

COLOURS = "real"


@figure("s14-06-lab-knot", size=(FULL, 2.05), kind="drawing",
        alt="Three steps. (a) Two balloons tied neck to neck on one line. (b) A second pair lies across the first one, and the four make a flat "
            "cross. An arrow shows the twist. (c) The four balloons after the twist stand in the directions of a tetrahedron.")
def knot(c):
    page(c, FULL, 2.05)
    flat = {"turn": 0.0, "tilt": 0.0, "at": (2.15, 2.85), "scale": 0.95}
    form = {"length": 1.8, "width": 0.62}
    for k, s in enumerate((-1, 1)):
        balloon(c, (s, 0, 0), flat, BALLOON[0], start=0.05, **form)[1]()
    c.rounded_rect(2.05, 2.72, 2.25, 2.98, 0.04, fill="white", color="ink", width=1.0)
    c.arrow((2.15, 3.95), (2.15, 3.08), width=0.8)
    c.text((2.15, 4.12), "tied necks", size="footnotesize")
    flat["at"] = (6.75, 2.85)
    for k, d in enumerate(((0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0))):
        balloon(c, d, flat, BALLOON[2 if k < 2 else 0], start=0.05, **form)[1]()
    c.rounded_rect(6.65, 2.72, 6.85, 2.98, 0.04, fill="white", color="ink", width=1.0)
    ring = [(6.75 + 0.95 * math.cos(t), 2.85 + 0.95 * math.sin(t)) for t in np.radians(np.linspace(28, 62, 20))]
    c.path(ring, width=1.6, arrow="->")
    c.text((7.75, 3.85), "one twist", pos="right", size="footnotesize")
    way = domains.directions(4)[0]
    balloons(c, way, 36, 14, 0.95, (11.45, 2.7), **form)
    for x, t in ((2.15, "(a) a pair"), (6.75, "(b) two pairs, crossed"), (11.45, "(c) after the twist")):
        c.text((x, 0.35), t, size="small")
