"""S14, Chapter 3, fig:brg-lab-triangle. The triangle in the room and the one at the film have the same angle."""

import math

from _s14_03 import LATE, RED, STRUT, along, page, tint

from chb.figlib import FULL, figure

A = 18.4


@figure("s14-03-lab-angle-from-two-lengths", size=(FULL, 2.45), kind="graph",
        alt="Two right triangles with the same small angle theta. The left one is the room: the longest side is the long side, from the film to the picture, and the side opposite the angle is the short side, from the lamp to the picture. The right one is at the film: the longest side is the step, and the side opposite the angle is one wavelength.")
def two_lengths(c):
    page(c, FULL, 2.45)
    o = (0.6, 2.0)
    q = (6.6, 2.0)
    p = (6.6, 2.0 + 6.0 * math.tan(math.radians(A)))
    c.path([o, q, p], closed=True, color="ink", width=1.0, fill=tint(RED, 0.92))
    c.segment(o, p, color=RED, width=2.2)
    c.segment(q, p, color=LATE, width=3.0)
    c.right_angle(q, o, p)
    c.angle(o, q, p, r=52, label=r"\theta")
    c.text((3.2, 3.55), STRUT + "long side", pos="center", color=RED)
    c.text((6.45, 2.95), STRUT + "short side", pos="left", color=LATE, gap=0)
    c.text((0.35, 1.6), STRUT + "film", pos="right", gap=0)
    c.text((6.6, 1.6), STRUT + "lamp")
    c.text((6.6, p[1] + 0.32), STRUT + "picture")
    c.text((3.6, 0.45), STRUT + "in your room")
    a, b = (9.4, 5.1), (9.4, 1.6)
    late = 3.5 * math.sin(math.radians(A))
    foot = along(b, A, late)
    c.path([a, b, foot], closed=True, color="ink", width=1.0, fill=tint(RED, 0.92))
    c.segment(a, b, color=RED, width=2.2)
    c.segment(b, foot, color=LATE, width=3.0)
    c.right_angle(foot, a, b)
    c.angle(a, b, foot, r=52, label=r"\theta")
    for g in (a, b):
        c.circle(g, 0.08, color="ink", fill="white", width=1.0)
    c.text((9.2, 3.35), STRUT + "step", pos="left", color=RED, gap=0)
    c.text((10.1, 1.38), STRUT + "wavelength", pos="right", color=LATE, gap=0)
    c.text((9.9, 0.45), STRUT + "at the film, far too large")
