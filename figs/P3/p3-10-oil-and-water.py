"""P3, Chapter 10, fig:mix-oil-and-water. A water molecule in the crowd and one at the edge of the oil."""

import math

from _p3 import page
from _p3_10 import FIRST, SECOND, lines, tint

from chb.figlib import FULL, figure

H = 2.8


def water(c, p, way, strong=False):
    """A water molecule: a blue oxygen with two small white hydrogens, the middle between them in the direction way."""
    for s in (-52, 52):
        a = math.radians(way + s)
        c.circle((p[0] + 0.33 * math.cos(a), p[1] + 0.33 * math.sin(a)), 0.15, fill="white", color=SECOND, width=0.8)
    c.circle(p, 0.27, fill=tint(SECOND, 0.1 if strong else 0.5), color=SECOND, width=1.0)


def bar(c, p, q, free=False):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    a, b = (p[0] + 0.5 * u[0], p[1] + 0.5 * u[1]), (q[0] - 0.42 * u[0], q[1] - 0.42 * u[1])
    c.segment(a, b, color="muted" if free else "ink", width=2.0, dash="dotted")


@figure("p3-10-oil-and-water", size=(FULL, H), kind="particles",
        alt="Left, a molecule of water with four molecules of water round it, joined to each by a dotted hydrogen bond. Right, a molecule of water beside a long chain of "
            "oil: two hydrogen bonds go to other water molecules, and two dashed empty places face the oil.")
def edge(c):
    page(c, FULL, H)
    m = (3.1, 3.75)
    for q, way in (((1.3, 5.2), 100), ((4.9, 5.2), 80), ((1.3, 2.3), 91), ((4.9, 2.3), 89)):
        bar(c, m, q)
        water(c, q, way)
    water(c, m, 90, strong=True)
    c.text((3.1, 6.55), "water among water")
    c.text((3.1, 0.55), "four partners")
    x = 7.6
    m = (9.4, 3.75)
    c.path([(10.6, 1.2), (13.1, 1.2), (13.1, 6.1), (10.6, 6.1)], closed=True, color=None, fill=tint(FIRST, 0.85))
    for q, way in (((x, 5.2), 13), ((x, 2.3), 91)):
        bar(c, m, q)
        water(c, q, way)
    for q in ((10.5, 4.75), (10.5, 2.75)):
        c.circle((q[0] - 0.05, q[1]), 0.3, color="ink", dash="dashed", width=0.8, fill="white")
    water(c, m, 0, strong=True)
    zig = [(11.65 + (0.32 if k % 2 else 0), 1.55 + 0.44 * k) for k in range(10)]
    c.path(zig, color=FIRST, width=2.2)
    zig = [(12.45 + (0.32 if k % 2 else 0), 1.75 + 0.44 * k) for k in range(9)]
    c.path(zig, color=FIRST, width=2.2)
    c.text((10.2, 6.55), "water beside oil")
    lines(c, (10.2, 0.55), ("two partners, two places empty",))
