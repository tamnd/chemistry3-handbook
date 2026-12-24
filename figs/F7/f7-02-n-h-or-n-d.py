"""F7, Chapter 2, fig:knd-n-h-or-n-d. Two paper plates over each other, straight and turned, with three and with four corners."""

import math

from _f7 import MIRROR, TURN, _spot, mark, page
from _f7_02 import box_name, fits, half_turn, mirror, ring

from chb.figlib import FULL, figure, tint


@figure("f7-02-n-h-or-n-d", size=(FULL, 3.0), kind="drawing",
        alt="Four pairs of plates, at a slant and from the top. Two triangles with corners over corners: the box D3h. Two triangles turned by 60 degrees: D3d. Two squares with corners over corners: D4h. Two squares turned by 45 degrees: D4d. In the straight pairs the blue axes across and the orange mirrors lie on the same lines. In the turned pairs the mirrors stand halfway between the axes.")
def four(c):
    page(c, FULL, 3.0)
    for k, (n, twist, name) in enumerate(((3, 0, "D3h"), (3, 60, "D3d"), (4, 0, "D4h"), (4, 45, "D4d"))):
        x = 1.68 + 3.365 * k
        top, low = ring(n, 1.0, 0.6, 90), ring(n, 1.0, -0.6, 90 + twist)
        both = [*top, *low]
        lines = [90 + twist / 2 + 180 * j / n for j in range(n)]
        planes = [90 + 180 * j / n for j in range(n)]
        for a, b in zip(lines, planes, strict=True):
            a, b = math.radians(a), math.radians(b)
            assert fits(both, half_turn((math.cos(a), 0, math.sin(a)))) and fits(both, mirror((-math.sin(b), 0, math.cos(b))))
        assert fits(both, mirror((0, 1, 0))) == (twist == 0)
        view = (14, 20, 1.2, (x, 5.65))
        for plate, fill in ((low, "light"), (top, tint("muted", 0.45))):
            c.path([_spot(p, *view)[0] for p in plate], closed=True, color="ink", width=1.1, fill=fill, opacity=0.85)
        for p in top:                                                             # sticks from each upper corner to the nearest lower ones
            near = min(math.dist(p, q) for q in low)
            for q in low:
                if math.dist(p, q) < near + 0.01:
                    c.segment(_spot(p, *view)[0], _spot(q, *view)[0], color="muted", width=0.8)
        at, r = (x, 2.45), 0.9
        spots = [[(at[0] + s * r * p[0], at[1] + s * r * p[2]) for p in plate] for plate, s in ((low, 1.0 if twist else 1.18), (top, 1.0))]
        c.path(spots[0], closed=True, color="muted", width=1.1, fill="light")
        c.path(spots[1], closed=True, color="ink", width=1.3, fill=tint("muted", 0.45), opacity=0.85)
        for b in planes:
            u = (math.cos(math.radians(b)), math.sin(math.radians(b)))
            c.segment((at[0] - 1.45 * u[0], at[1] - 1.45 * u[1]), (at[0] + 1.45 * u[0], at[1] + 1.45 * u[1]), color=MIRROR, width=1.8 if not twist else 1.3, dash="dashed")
        for a in lines:
            u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
            c.segment((at[0] - 1.3 * u[0], at[1] - 1.3 * u[1]), (at[0] + 1.3 * u[0], at[1] + 1.3 * u[1]), color=TURN, width=0.9)
            mark(c, (at[0] + 1.42 * u[0], at[1] + 1.42 * u[1]), 2, 0.14)
        mark(c, at, n, 0.17)
        c.label((x, 0.4), box_name(name), pos="center")
        if k:
            c.segment((x - 1.68, 0.2), (x - 1.68, 7.4), color="light", width=0.7)
