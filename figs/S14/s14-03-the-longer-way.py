"""S14, Chapter 3, fig:brg-the-longer-way. The two pieces by which the lower ray goes farther."""

import math

from _s14_03 import LATE, RAY, STRUT, along, ion, layer, page, tint

from chb.figlib import FULL, figure

A, D = 24.0, 2.6


@figure("s14-03-the-longer-way", size=(FULL, 2.7), kind="crystal",
        alt="Two layers of balls, the distance d apart. Two violet rays come in side by side from the left. One reflects at a ball of the upper layer, the other at the ball under it. From the upper ball two dashed lines meet the lower ray at right angles, one before and one after its turning point. The two pieces of the lower ray between the dashed lines are thick and orange. The angle theta stands at the layer and in the narrow triangles.")
def longer_way(c):
    page(c, FULL, 2.7)
    x, y = 6.73, 4.05
    p, q = (x, y), (x, y - D)
    for v in (y, y - D):
        layer(c, x - 5.94, x + 5.94, v, step=0.66, r=(0.09, 0.13), pale=True)
    late = D * math.sin(math.radians(A))
    a, b = along(q, 180 - A, late), along(q, A, late)
    c.path([p, a, q], closed=True, color=None, fill=tint(LATE, 0.85))
    c.path([p, b, q], closed=True, color=None, fill=tint(LATE, 0.85))
    for v, far in ((p, 5.6), (q, 6.4)):
        c.segment(along(v, 180 - A, far), v, color=RAY, width=1.4)
        c.arrow(along(v, 180 - A, far), along(v, 180 - A, far - 1.5), color=RAY, width=1.4)
        c.arrow(v, along(v, A, far), color=RAY, width=1.4)
    for u in (a, b):
        c.segment(p, u, color="ink", width=1.0, dash="dashed")
        c.segment(u, q, color=LATE, width=3.8)
        c.right_angle(u, p, q)
    c.segment(p, q, color="ink", width=1.0)
    ion(c, *p, True, 0.13, sign=False)
    ion(c, *q, True, 0.13, sign=False)
    c.angle(p, along(p, 180 - A, 1), along(p, 180, 1), r=52, label=r"\theta")
    c.angle(p, a, q, r=34, label=r"\theta")
    c.angle(p, q, b, r=34, label=r"\theta")
    c.path([(x + 5.2, y), (x + 5.2, y - D)], color="ink", width=0.9, arrow="<->")
    c.label((x + 5.2, y - D / 2 - 0.55), "d", pos="right", gap=4)
    c.text((x, 0.65), STRUT + "the longer way", color=LATE)
    c.text((1.0, 6.45), STRUT + "ray 1", color=RAY)
    c.text((0.75, 3.55), STRUT + "ray 2", color=RAY)
