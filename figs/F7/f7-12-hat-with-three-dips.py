"""F7, Chapter 12, fig:brk-hat. The energy over the plane of the two ways to change the form, from the side and from above."""

import math

import numpy as np
from _f7_12 import DARK, SIX, TURN, WRONG, page, paint, polar, six, tint

from chb.figlib import FULL, figure

A, K, B = 1.0, 1.0, 0.11
LOW = -A * A / (2 * (K - 2 * B))                          # the three dips
PASS = -A * A / (2 * (K + 2 * B))                         # the three passes between them


def energy(r, t):
    return -A * r + K * r * r / 2 - B * r * r * math.cos(3 * t)


def rings(e, t):
    """The two distances from the middle at which the energy is e in the direction t, or None."""
    k = K - 2 * B * math.cos(3 * t)
    root = A * A + 2 * e * k
    return ((A - math.sqrt(root)) / k, (A + math.sqrt(root)) / k) if root >= 0 else None


def shade(e):
    return tint(TURN, min(0.93, max(0.12, 0.2 + 0.85 * (e - LOW) / -LOW)))


@figure("f7-12-hat-with-three-dips", size=(FULL, 3.5), kind="energy-profile",
        alt="Left, a surface like a hat with a peak in the middle and a ring round it. A ball stands on the peak. Right, the same surface from above with lines of equal energy: three dips at 0, 120 and 240 degrees, each with a small octahedron that is long along z, x or y, and three passes at 60, 180 and 300 degrees.")
def hat(c):
    page(c, FULL, 3.5)
    assert abs(energy(A / (K - 2 * B), 0) - LOW) < 1e-12 and abs(energy(A / (K + 2 * B), math.pi) - PASS) < 1e-12 and LOW < PASS < 0
    mid, s, h = (3.05, 5.2), 1.45, 3.4

    def spot(r, t):
        x, y = r * math.cos(t - 0.5), r * math.sin(t - 0.5)
        return (mid[0] + s * x, mid[1] + 0.5 * s * y + h * energy(r, t)), y
    parts = []
    rs, ts = np.linspace(0, 2.0, 15), np.linspace(0, 2 * math.pi, 49)
    for i in range(14):
        for j in range(48):
            q = [spot(rs[i + a], ts[j + b]) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            e = energy((rs[i] + rs[i + 1]) / 2, (ts[j] + ts[j + 1]) / 2)
            parts.append((-sum(d for _, d in q), lambda q=q, e=e: c.path([a for a, _ in q], closed=True, fill=shade(e), color="white", width=0.3)))
    paint(parts)
    c.circle((mid[0], mid[1] + 0.13), 0.13, fill=WRONG, color="white", width=0.6)
    c.text((3.05, 0.45), "the peak and the ring", size="small", tick=True)
    at, u = (9.85, 4.6), 0.9
    turn = np.linspace(0, 2 * math.pi, 145)

    def loop(e, side):
        return [polar(u * rings(e, t)[side], math.degrees(t), at) for t in turn]
    c.circle(at, 2.7 * u, fill=shade(0.3), color="#94A3B8", width=0.8)
    for e in (0.0, -0.15, -0.28, -0.37):
        c.path(loop(e, 1), closed=True, fill=shade(e - 0.05), color=TURN, width=0.8)
    for deg in (0, 120, 240):
        for e in (-0.45, -0.55):
            reach = math.acos((K + A * A / (2 * e)) / (2 * B)) / 3
            side = np.linspace(-reach, reach, 41)
            ends = [rings(e + 1e-12, t) or (A / (K - 2 * B * math.cos(3 * t)),) * 2 for t in side]
            pts = [polar(u * r[1], deg + math.degrees(t), at) for r, t in zip(ends, side, strict=True)] + [polar(u * r[0], deg + math.degrees(t), at) for r, t in zip(ends[::-1], side[::-1], strict=True)]
            c.path(pts, closed=True, fill=shade(e - 0.04), color=TURN, width=0.8)
    for e in (-0.37, -0.28, -0.15):
        c.path(loop(e, 0), closed=True, fill=shade(e + 0.05), color=TURN, width=0.8)
    c.circle(at, 0.1, fill=WRONG, color="white", width=0.5)
    for k in range(6):
        long = k % 2 == 0
        q = 0.3 if long else -0.2
        axis = {0: 2, 120: 0, 240: 1}[60 * k if long else (60 * k + 180) % 360]
        places = tuple(tuple(a * (1 + (q if p[axis] else -q / 2)) for a in p) for p in SIX)
        x, y = polar(3.05, 60 * k, at)
        paint(six(c, (28, 20, 0.42, (x, y)), places, r=0.2, width=1.3))
        r = A / (K - 2 * B * (1 if long else -1))
        c.circle(polar(u * r, 60 * k, at), 0.08 if long else 0.07, fill=DARK if long else "white", color=DARK, width=0.9)
    c.text((9.95, 0.45), "from above: three dips, three passes", size="small", tick=True)
