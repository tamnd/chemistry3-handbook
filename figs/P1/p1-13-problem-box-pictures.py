"""P1, Chapter 13, fig:gas-problem-box-pictures. One gas in five states; the reader finds temperature and pressure."""

import math

import numpy as np
from _p1_13 import AIR, PUSH

from chb.figlib import FULL, figure

L, H, N, R, ARROW = 9.0, 6.0, 10, 0.3, 1.15
# name, length of the box, factor of the speed, place
STATES = (("start: 300 K, 100 kPa", 1, 1, 0, 9.4), ("A", 0.5, 1, 14.5, 9.4), ("B", 1, math.sqrt(2), 24.5, 9.4),
          ("C", 2, math.sqrt(2), 0, 0), ("D", 0.5, math.sqrt(0.5), 24.5, 0))
FOUND = {n: (300 * k * k, 100 * k * k / s) for n, s, k, _, _ in STATES}
assert {n: tuple(round(v) for v in t) for n, t in FOUND.items() if len(n) == 1} == {
    "A": (300, 200), "B": (600, 200), "C": (600, 100), "D": (150, 100)}


def meets(a, b):
    """Does the arrow of a end on the ball b in the narrow box A?"""
    x, y = ((a[0] - b[0]) * (L / 2 - 0.7) + ARROW * math.cos(a[2]), (a[1] - b[1]) * H + ARROW * math.sin(a[2]))
    return math.hypot(x, y) < 0.65


def crowd():
    """Places and ways of flight: apart in half the box, and no arrow leaves the box in any state."""
    rng, out, inside = np.random.default_rng(12), [], lambda v, high: 0.12 < v < high - 0.12
    while len(out) < N:
        u, v, way = *rng.uniform((0.08, 0.12), (0.92, 0.88)), rng.uniform(0, 2 * math.pi)
        ends = [(0.35 + u * (s * L - 0.7) + ARROW * k * math.cos(way), v * H + ARROW * k * math.sin(way), s * L)
                for _, s, k, _, _ in STATES]
        if (all(inside(x, long) and inside(y, H) for x, y, long in ends)
                and all(math.hypot((u - q[0]) * L / 2, (v - q[1]) * H) > 1.15 for q in out)
                and not any(meets((u, v, way), q) or meets(q, (u, v, way)) for q in out)):
            out.append((u, v, way))
    return out


CROWD = crowd()


@figure("p1-13-problem-box-pictures", size=(FULL, 2.7), kind="particles",
        alt="Five boxes with a piston and the same ten molecules with arrows. The first is the start, 300 K and 100 kPa. "
            "A has half the length and arrows as at the start. B has the same length and arrows 1.4 times as long. C has "
            "twice the length and arrows 1.4 times as long. D has half the length and arrows 0.7 times as long.")
def box_pictures(c):
    for name, s, k, x, y in STATES:
        c.path([(x + s * L + 1.6, y + H), (x, y + H), (x, y), (x + s * L + 1.6, y)], width=1.0)
        c.polygon([(x + s * L, y), (x + s * L + 0.5, y), (x + s * L + 0.5, y + H), (x + s * L, y + H)], fill="light", width=0.9)
        c.text((x, y + H + 0.9), name, pos="right")
        for u, v, way in CROWD:
            q = (x + 0.35 + u * (s * L - 0.7), y + v * H)
            c.arrow(q, (q[0] + ARROW * k * math.cos(way), q[1] + ARROW * k * math.sin(way)), color=PUSH, width=1.1)
            c.circle(q, R, color=AIR, fill=AIR)
