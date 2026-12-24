"""F7, Chapter 13, fig:wlp-ice. The oxygen atoms round one screw axis of ice, from above and unrolled."""

import math

import numpy as np
from _f7_13 import A_ICE, C_ICE, GLIDE, SAME, STEP, TURN, WRONG, ice, page, tint

from chb.figlib import FULL, figure


@figure("f7-13-ice-and-its-moves", size=(FULL, 3.3), kind="drawing",
        alt="On the left the oxygen atoms of ice from above, as a net of six-sided rings. A six-sided sign marks a screw axis in the middle of a ring, and a green dotted line marks a glide plane. On the right the ring round the axis is unrolled: to the right runs the angle from 0 to 360 degrees, upward the height. Grey rings are the atoms. Red crosses show where they come after a turn by 60 degrees, beside the places. An arrow shows that a push by half of c brings them onto the places.")
def f(c):
    page(c, FULL, 3.3)
    s, o = 0.36, (3.0, 4.4)
    box = (0.15, 1.5, 5.9, 7.35)
    atoms = ice(3)
    low = sorted({(round(x, 3), round(y, 3)) for x, y, _ in atoms})
    near = [p for p in low if box[0] + 0.12 < o[0] + s * p[0] < box[2] - 0.12 and box[1] + 0.12 < o[1] + s * p[1] < box[3] - 0.12]
    for i, p in enumerate(near):
        for q in near[i + 1:]:
            if abs(math.dist(p, q) - A_ICE / math.sqrt(3)) < 0.01:
                c.segment((o[0] + s * p[0], o[1] + s * p[1]), (o[0] + s * q[0], o[1] + s * q[1]), color="light", width=2.2)
    for p in near:
        c.circle((o[0] + s * p[0], o[1] + s * p[1]), 0.13, color=None, fill=SAME)
    c.segment((box[0], o[1]), (box[2], o[1]), color=GLIDE, width=1.5, dash="dotted")
    c.polygon([(o[0] + 0.24 * math.cos(math.radians(60 * k)), o[1] + 0.24 * math.sin(math.radians(60 * k))) for k in range(6)], color=None, fill=TURN)
    R = A_ICE / math.sqrt(3)
    ring = sorted((round(math.degrees(math.atan2(y, x))) % 360, z) for x, y, z in ice(2, (-1, 2)) if abs(math.hypot(x, y) - R) < 0.01)
    assert len(ring) == 48 and {w for w, _ in ring} == {30, 90, 150, 210, 270, 330}
    for w, z in ring:
        assert any((w + 60) % 360 == v and abs(z + C_ICE / 2 - g) < 0.01 for v, g in ring) or z > 1.4 * C_ICE
        assert not any((w + 60) % 360 == v and abs(z - g) < 0.5 for v, g in ring)
    X, Y = (lambda w: 7.35 + w / 360 * 5.7), (lambda z: 2.35 + 0.46 * z)
    c.path([(X(0), 1.75), (X(360), 1.75), (X(360), 7.35), (X(0), 7.35)], closed=True, color="ink", fill="#F8FAFC", width=1.0)
    for w, z in ring:
        if 1.9 < Y(z) < 7.2:
            c.circle((X(w), Y(z)), 0.15, color="muted", fill=tint(SAME, 0.6), width=0.8)
            v = (w + 60) % 360
            for d in (1, -1):
                c.segment((X(v) - 0.1, Y(z) - 0.1 * d), (X(v) + 0.1, Y(z) + 0.1 * d), color=WRONG, width=1.5)
    z0 = min(z for w, z in ring if w == 90 and z > 0)
    c.arrow((X(90), Y(z0)), (X(150), Y(z0)), color=TURN, width=1.6)
    c.arrow((X(150), Y(z0)), (X(150), Y(z0 + C_ICE / 2)), color=STEP, width=2.0)
    for j in (0, 1):
        c.segment((X(0) - 0.1, Y(C_ICE * j)), (X(0), Y(C_ICE * j)), width=0.9)
    c.segment((6.95, Y(0)), (6.95, Y(C_ICE)), width=0.9)
    c.label((6.62, Y(C_ICE / 2)), "c", pos="center")
    for w in (0, 180, 360):
        c.label((X(w), 1.35), rf"{w}^\circ", pos="center", size="small")
    c.text((3.0, 0.75), "from above", size="small")
    c.text((10.2, 0.75), "the ring round the axis, unrolled", size="small")
    c.text((10.2, 0.25), "crosses: turned by 60° without the push", size="small", color=WRONG)
