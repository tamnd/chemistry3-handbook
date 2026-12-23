"""E1, Chapter 8, fig:lau-drum. The drum lifts a shirt, the shirt falls into the water, and a drum that is too full."""

import math

from _e1 import page, tint
from _e1_08 import STRUT, frame

from chb.figlib import FILL, FULL, figure

CLOTH = "#86198F"


def cloth(c, p, r, turn=0.0, colour=CLOTH):
    """A wet ball of cloth with two folds."""
    pts = []
    for a in range(0, 360, 8):
        t = math.radians(a)
        q = r * (1 + 0.13 * math.sin(3 * t + turn) + 0.07 * math.sin(5 * t + 2 * turn))
        pts.append((p[0] + q * math.cos(t), p[1] + 0.8 * q * math.sin(t)))
    c.path(pts, closed=True, color=colour, width=1.0, fill=tint(colour, 0.72))
    for s in (-0.25, 0.2):
        c.path([(p[0] - 0.55 * r, p[1] + s * r), (p[0], p[1] + (s + 0.22) * r), (p[0] + 0.55 * r, p[1] + s * r)], color=colour, width=0.7)


@figure("e1-08-drum-lifts-and-drops", size=(FULL, 2.2), kind="apparatus",
        alt="Three drums seen from the front, each with three ribs and water at the bottom. One: a rib lifts a ball of cloth up the wall. Two: the cloth falls through the air "
            "into the water, and water is pressed out of it. Three: the drum is full of cloth, and nothing can fall.")
def drum(c):
    page(c, FULL, 2.2)
    r = 1.95
    for k, t in enumerate(("a rib lifts the cloth", "the cloth falls", "too full: nothing falls")):
        x0 = 0.05 + 4.5 * k
        frame(c, x0, 0.1, x0 + 4.35, 4.85, t, k + 1)
        m = (x0 + 2.17, 2.35)
        a = math.degrees(math.asin(0.55))
        c.path([(m[0] + r * math.cos(math.radians(180 + a + (180 - 2 * a) * i / 40)), m[1] + r * math.sin(math.radians(180 + a + (180 - 2 * a) * i / 40))) for i in range(41)],
               closed=True, color=None, fill=tint("#0284C7", 0.7), layer=FILL)
        c.circle(m, r, color="ink", width=1.6)
        for b in (20, 140, 260):
            q = [(m[0] + d * math.cos(math.radians(b + e)), m[1] + d * math.sin(math.radians(b + e))) for d, e in ((r, -9), (0.72 * r, 0), (r, 9))]
            c.path(q, closed=True, color="ink", width=1.0, fill="#9CA3AF")
        if k < 2:
            c.path([(m[0] + 2.1 * math.cos(math.radians(v)), m[1] + 2.1 * math.sin(math.radians(v))) for v in range(-60, -9, 2)], color="muted", width=1.0)
            c.arrow((m[0] + 2.1 * math.cos(math.radians(-12)), m[1] + 2.1 * math.sin(math.radians(-12))), (m[0] + 2.1 * math.cos(math.radians(-4)), m[1] + 2.1 * math.sin(math.radians(-4))),
                    color="muted", width=1.0)
        if k == 0:
            cloth(c, (m[0] + 1.05, m[1] + 1.1), 0.5)
            c.arrow((m[0] + 0.45, m[1] - 0.2), (m[0] + 0.7, m[1] + 0.7), width=1.1)
        if k == 1:
            cloth(c, (m[0] - 0.1, m[1] - 0.75), 0.58, 1.2)
            c.arrow((m[0] - 0.1, m[1] + 1.35), (m[0] - 0.1, m[1] - 0.15), width=1.1)
            for v in (200, 235, 305, 340):
                u = (math.cos(math.radians(v)), math.sin(math.radians(v)))
                c.arrow((m[0] - 0.1 + 0.6 * u[0], m[1] - 0.8 + 0.5 * u[1]), (m[0] - 0.1 + 0.95 * u[0], m[1] - 0.8 + 0.8 * u[1]), color="#0284C7", width=1.0)
        if k == 2:
            for i, (u, v) in enumerate(((-1.05, 0.75), (0.0, 1.2), (1.0, 0.95), (-1.15, -0.35), (-0.05, 0.2), (0.85, -0.05), (-0.65, -1.15), (0.35, -0.85), (1.05, -0.95))):
                cloth(c, (m[0] + u, m[1] + v), 0.57, 0.9 * i, CLOTH if i % 2 else "#0F6868")
