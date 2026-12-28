"""The transfer RNA of the entry 1EHZ in B3 Chapter 8: as a leaf on paper and as a band in space. Places from data/B3/transfer-rna.

    leaf(c, 3.2, 4.6)          the 76 units on paper; gives the places of the units
    tube(c, places, x, y, s)   the chain as a smooth band
    flat(p)                    a place of the entry, turned so that the word is below and the load at the right
    ARMS, arm(n)               the parts of the chain with their colours, and the part of the unit n
"""

import math

from _b3 import EDGE, GREY, tint
from _b3_01 import words
from _b3_08 import PATH

ARMS = {"stem": ("#0F6868", (*range(1, 8), *range(66, 77))), "left": ("#1D4ED8", range(10, 26)), "word": ("#BE123C", range(27, 44)), "right": ("#B45309", range(49, 66))}
PAIRS = [(k, 73 - k) for k in range(1, 8)] + [(10 + k, 25 - k) for k in range(4)] + [(27 + k, 43 - k) for k in range(5)] + [(49 + k, 65 - k) for k in range(5)]
TURN = (0.2566, 0.9665)


def arm(n):
    return next((ink for ink, units in ARMS.values() if n in units), GREY)


def flat(p):
    """A turn in the plane of the L: the word comes to the bottom."""
    a, b = TURN
    return a * p[0] - b * p[1], b * p[0] + a * p[1], p[2]


def _loop(p, q, n, high, out):
    """n places on an arc from p to q that goes high to the side out, a unit vector."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    side = ((q[0] - p[0]) / 2, (q[1] - p[1]) / 2)
    wide = 0.62 / math.hypot(*side)
    got = []
    for k in range(1, n + 1):
        t = math.pi * (-0.18 + 1.36 * k / (n + 1))
        u, v = -math.cos(t) * wide, 0.45 * high + 0.62 * math.sin(t)
        got.append((m[0] + u * side[0] + v * out[0], m[1] + u * side[1] + v * out[1]))
    return got


def leaf_places(x, y, s=0.33):
    """The place of each unit; (x, y) is the middle of the leaf."""
    at, h = {}, 0.3
    for k in range(7):
        at[1 + k], at[72 - k] = (x - h, y + 0.95 + (6 - k) * s), (x + h, y + 0.95 + (6 - k) * s)
    for k in range(4):
        at[73 + k] = (x + h, y + 0.95 + (7 + k) * s)
        at[10 + k], at[25 - k] = (x - 1.0 - k * s, y + h), (x - 1.0 - k * s, y - h)
    for k in range(5):
        at[27 + k], at[43 - k] = (x - h, y - 0.95 - k * s), (x + h, y - 0.95 - k * s)
        at[49 + k], at[65 - k] = (x + 1.0 + k * s, y - h), (x + 1.0 + k * s, y + h)
    at[8], at[9], at[26] = (x - 0.45, y + 0.62), (x - 0.72, y + 0.55), (x - 0.62, y - 0.62)
    for k, p in enumerate(((0.48, -0.66), (0.62, -1.0), (0.93, -1.18), (1.2, -0.98), (1.13, -0.64))):
        at[44 + k] = (x + p[0], y + p[1])
    for first, last, out in ((14, 21, (-1, 0)), (32, 38, (0, -1)), (54, 60, (1, 0))):
        for k, p in enumerate(_loop(at[first - 1], at[last + 1], last - first + 1, 1.05, out)):
            at[first + k] = p
    return at


def leaf(c, x, y, names, r=0.15, hot=(34, 35, 36)):
    at = leaf_places(x, y)
    for a, b in PAIRS:
        c.segment(at[a], at[b], color=EDGE, width=1.0)
    c.path([at[n] for n in range(1, 77)], color=GREY, width=1.0)
    for n, p in at.items():
        ink = arm(n)
        c.circle(p, r * (1.25 if n in hot else 1), fill=ink if n in hot else tint(ink, 0.75), color=ink, width=0.8)
        if n in hot:
            words(c, *p, names[n - 1], colour="white", size="footnotesize")
    return at


def tube(c, places, x, y, scale, width=5.0, steps=4):
    """A smooth band through the places of the units 1 to 76 in the colours of the arms; what lies in front covers what lies behind."""
    parts, n = [], len(places)
    for k in range(n - 1):
        a, b, g, d = (places[min(max(k + j, 0), n - 1)] for j in (-1, 0, 1, 2))
        def at(t, a=a, b=b, g=g, d=d):
            return tuple(0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t + (3 * q - p - 3 * r + s) * t**3) for p, q, r, s in zip(a, b, g, d, strict=True))
        pts = [at(j / steps) for j in range(steps + 1)]
        parts += [((u[2] + v[2]) / 2, u, v, arm(k + 2 if j >= steps / 2 else k + 1)) for j, (u, v) in enumerate(zip(pts, pts[1:], strict=False))]
    for _, u, v, ink in sorted(parts, key=lambda q: q[0]):
        p, q = (x + scale * u[0], y + scale * u[1]), (x + scale * v[0], y + scale * v[1])
        far = math.dist(p, q) or 1.0
        e = (0.025 * (q[0] - p[0]) / far, 0.025 * (q[1] - p[1]) / far)
        c.segment(p, q, color="white", width=width + 1.8)
        c.segment((p[0] - 2 * e[0], p[1] - 2 * e[1]), (q[0] + 2 * e[0], q[1] + 2 * e[1]), color=ink, width=width)


__all__ = ["ARMS", "PAIRS", "PATH", "arm", "flat", "leaf", "leaf_places", "tube"]
