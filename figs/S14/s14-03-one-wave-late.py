"""S14, Chapter 3, fig:brg-one-wave-late. The longer way of the lower ray behind two gaps, as a side of a triangle."""

import math

from _s14_03 import LATE, RED, STEEL, STRUT, along, page, tint

from chb.figlib import FULL, figure

ANGLE = 24.0


@figure("s14-03-one-wave-late", size=(FULL, 2.7), kind="graph",
        alt="A film from the side with two gaps. Light comes from the left. From each gap a ray goes to the upper right in the same direction. A line from the upper gap meets the lower ray at a right angle. It cuts a piece from the lower ray, marked one wavelength. The distance of the gaps is marked step. The same angle stands at the ray and in the small triangle.")
def one_wave_late(c):
    page(c, FULL, 2.7)
    x, a, b = 5.0, 4.75, 1.75
    for y0, y1 in ((0.25, b - 0.13), (b + 0.13, a - 0.13), (a + 0.13, 6.5)):
        c.path([(x - 0.1, y0), (x + 0.1, y0), (x + 0.1, y1), (x - 0.1, y1)], closed=True, color="ink", width=0.8, fill=STEEL)
    for k in (1, 2, 3):
        u = x - k * (a - b) * math.sin(math.radians(ANGLE))
        c.segment((u, 0.7), (u, 5.9), color=tint(RED, 0.45), width=1.6)
    c.arrow((0.3, 3.25), (3.6, 3.25), color=RED, width=1.4)
    c.text((2.4, 6.3), STRUT + "red light", color=RED)
    s = a - b
    late = s * math.sin(math.radians(ANGLE))
    foot = along((x, b), ANGLE, late)
    for p in ((x, a), (x, b)):
        c.arrow(p, along(p, ANGLE, 4.4 if p[1] == a else 7.4), color=RED, width=1.2)
    c.segment((x, b), foot, color=LATE, width=3.6)
    c.path([(x, a), (x, b), foot], closed=True, color=None, fill=tint(LATE, 0.85))
    c.segment((x, a), foot, color="ink", width=1.0, dash="dashed")
    c.right_angle(foot, (x, a), (x, b))
    c.label(along((x, b), ANGLE, late / 2), r"\text{one wavelength}", pos=-50, color=LATE, gap=4)
    c.angle((x, a), (x, b), foot, r=30)
    c.label((x + 0.42, a - 1.5), r"\theta", pos="center")
    c.segment((x, a), (x + 3.0, a), color="muted", width=0.7, dash="dashed")
    c.angle((x, a), (x + 3, a), along((x, a), ANGLE, 3), r=48)
    c.label(along((x, a), ANGLE / 2, 2.05), r"\theta", pos="center")
    c.path([(x - 0.35, a), (x - 0.35, b)], color="ink", width=0.9, arrow="<->")
    c.text((x - 0.4, (a + b) / 2 - 0.65), STRUT + "step", pos="left")
    c.text((10.6, 5.7), STRUT + "in step", color=RED)
    # hills of the two waves stand side by side beyond the dashed line
    for k in range(1, 4):
        d = k * late
        p, q = along((x, a), ANGLE, d), along(foot, ANGLE, d)
        c.segment(p, q, color=tint(RED, 0.45), width=1.6)
