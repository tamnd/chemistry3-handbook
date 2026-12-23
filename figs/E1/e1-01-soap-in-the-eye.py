"""E1, Chapter 1, fig:soa-soap-in-the-eye. Four pictures: the lens comes out, water runs over the open eye, 15 minutes, and the telephone."""

import math

from _e1 import page
from _e1_01 import SKIN, STRUT, WATER, ellipse, polar, tint

from chb.figlib import FILL, FULL, figure

COLOURS = "real"


def eye(c, p, s=1.0):
    """An open eye with its middle at p."""
    c.path(ellipse((p[0], p[1] - 0.55 * s), 1.15 * s, 1.15 * s, a0=28.6, a1=151.4) + ellipse((p[0], p[1] + 0.55 * s), 1.15 * s, 1.15 * s, a0=208.6, a1=331.4), closed=True,
           color="ink", width=1.1, fill="white", layer=FILL)
    c.circle(p, 0.42 * s, color="ink", width=0.8, fill="#7C9CB0", layer=FILL)
    c.circle(p, 0.19 * s, color=None, fill="ink", layer=FILL)
    c.path(ellipse((p[0], p[1] - 0.35 * s), 1.35 * s, 1.4 * s, a0=50, a1=130), color=SKIN, width=2.4)


@figure("e1-01-soap-in-the-eye", size=(FULL, 1.9), kind="story",
        alt="Four pictures. An open eye with a contact lens beside it. An open eye with water that runs over it. A clock with a quarter of an hour marked. A "
            "telephone.")
def soap_in_the_eye(c):
    page(c, FULL, 1.9)
    xs = (1.75, 5.05, 8.4, 11.7)
    y = 3.0
    eye(c, (xs[0], y))
    c.path(ellipse((xs[0] + 1.0, y - 1.0), 0.32, 0.17), closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.8))
    c.arrow((xs[0] + 0.4, y - 0.4), (xs[0] + 0.78, y - 0.82), width=0.9)
    eye(c, (xs[1], y))
    for d, w in ((0, 0.16), (0.42, 0.07), (-0.36, 0.06)):
        pts = [(xs[1] - 1.25 + 2.55 * t, y + 1.35 + d * 0.5 - 1.05 * t - 1.35 * t * t) for t in [j / 20 for j in range(21)]]
        c.path([(a, b + w) for a, b in pts] + [(a, b - w) for a, b in reversed(pts)], closed=True, color=WATER, width=0.5, fill=tint(WATER, 0.6))
    p = (xs[2], y)
    c.circle(p, 1.2, color="ink", width=1.4, fill="white", layer=FILL)
    c.path([p, *ellipse(p, 1.1, 1.1, a0=90, a1=0)], closed=True, color=None, fill="#FCD34D", layer=FILL)
    for j in range(12):
        c.segment(polar(p, 30 * j, 1.0), polar(p, 30 * j, 1.14), color="ink", width=1.2 if j % 3 == 0 else 0.7)
    c.arrow(p, polar(p, 0, 0.95), color="ink", width=1.4)
    c.segment(p, polar(p, 90, 0.95), color="muted", width=1.0)
    c.circle(p, 0.05, color="ink", fill="ink")
    x = xs[3]
    c.rounded_rect(x - 0.65, y - 1.2, x + 0.65, y + 1.2, 0.16, color="ink", width=1.4, fill="#374151")
    c.rounded_rect(x - 0.52, y - 0.95, x + 0.52, y + 0.95, 0.05, color=None, fill="white")
    for i in range(3):
        for j in range(4):
            c.circle((x - 0.3 + 0.3 * i, y + 0.6 - 0.38 * j), 0.1, color="ink", width=0.6, fill="#E5E7EB")
    assert math.isclose(15 / 60 * 360, 90)
    for q, one, two in zip(xs, ("lens out,", "running water", "at least", "call the"), ("eye open", "at once", "15 minutes", "poison centre"), strict=True):
        c.text((q, 1.05), STRUT + one)
        c.text((q, 0.6), STRUT + two)
