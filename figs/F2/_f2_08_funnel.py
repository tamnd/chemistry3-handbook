"""A separating funnel for the figures of F2, Chapter 8, in centimetres of the real thing. A layer has the height that its volume gives it."""

import math

from _f2_08 import GOOD, PUSH, STEEL, WATER, tint  # noqa: F401

from chb.figlib import chem as ch

LIGHT = "#C98A1B"                       # an organic solvent; the real ones have no colour
WET = tint(WATER, 0.7)                  # the layer of water
OIL = tint(LIGHT, 0.68)                 # the layer of the solvent
SHAPE = [(0.3, 0.0), (0.3, 1.0), (0.55, 1.7), (3.25, 8.2), (3.5, 9.1), (3.45, 10.0), (3.0, 11.0), (2.2, 11.7), (1.3, 12.1), (0.95, 12.5), (0.95, 13.8)]
HOLDS = ch.glass.volume(SHAPE, 12.1)
assert 200 < HOLDS < 260


def cut(points, z):
    """The part of a polygon that is not above the height z."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1], strict=True):
        if y0 <= z:
            out.append((x0, y0))
        if (y0 - z) * (y1 - z) < 0:
            t = (z - y0) / (y1 - y0)
            out.append((x0 + t * (x1 - x0), z))
    return out


def area(points):
    return abs(sum(a * d - b * c for (a, b), (c, d) in zip(points, points[1:] + points[:1], strict=True))) / 2


class Funnel:
    """The places of a funnel that has been drawn."""


def funnel(c, at=(0, 0), layers=(), turn=0.0, stopper=True, tap=False, stem=5.0, full=False):
    """A separating funnel with the middle of its tap at `at`. layers is a list of (mL, fill) from the lowest; tap=True is an open tap; the funnel turns round the middle of its body."""
    a, mid = math.radians(turn), 7.0
    ca, sa = math.cos(a), math.sin(a)

    def P(u, v):
        return (at[0] + u * ca - (v - mid) * sa, at[1] + mid + u * sa + (v - mid) * ca)
    body = [P(r, z) for r, z in SHAPE] + [P(-r, z) for r, z in reversed(SHAPE)]
    s = Funnel()
    s.P, s.levels = P, []
    total, low = 0.0, None
    for ml, fill in layers:
        total += ml
        if turn % 360 == 0:
            y = at[1] + ch.glass.level(SHAPE, total)
        else:
            lo, hi, want = min(p[1] for p in body), max(p[1] for p in body), area(body) * total / ch.glass.volume(SHAPE)
            for _ in range(50):
                m = (lo + hi) / 2
                part = cut(body, m)
                lo, hi = (m, hi) if len(part) < 3 or area(part) < want else (lo, m)
            y = lo
        part = cut(body, y)
        if low is not None:
            part = [(p, -q) for p, q in cut([(p, -q) for p, q in part], -low)]
        c.path(part, closed=True, color=None, fill=fill)
        ends = sorted(p for p in part if abs(p[1] - y) < 1e-6)
        c.segment(ends[0], ends[-1], color="muted", width=0.7)
        s.levels.append(y)
        low = y
    if full:                                                     # the stem holds liquid too
        c.path([P(-0.3, 0), P(0.3, 0), P(0.3, -stem), P(-0.3, -stem)], closed=True, color=None, fill=layers[0][1])
    for side in (-1, 1):
        c.path([P(side * r, z) for r, z in SHAPE], width=1.1)
        c.path([P(side * 0.3, 0), P(side * 0.3, -stem)], width=1.0)
    c.path([P(-0.3, -stem), P(0.3, -stem + 0.5)], width=1.0)
    c.path([P(-0.75, -0.5), P(0.75, -0.5), P(0.75, 0.5), P(-0.75, 0.5)], closed=True, fill=tint(STEEL, 0.45), width=0.9)
    if tap:                                                      # the handle lies along the stem: open
        c.path([P(-0.22, -1.3), P(0.22, -1.3), P(0.22, 1.3), P(-0.22, 1.3)], closed=True, fill=GOOD, width=0.7)
    else:                                                        # across the stem: shut
        c.path([P(-1.7, -0.22), P(1.7, -0.22), P(1.7, 0.22), P(-1.7, 0.22)], closed=True, fill=PUSH, width=0.7)
    if stopper:
        c.path([P(-0.8, 13.0), P(0.8, 13.0), P(0.98, 13.9), P(1.6, 13.9), P(1.6, 14.7), P(-1.6, 14.7), P(-1.6, 13.9), P(-0.98, 13.9)], closed=True, fill=tint(STEEL, 0.5), width=0.9)
    s.mouth, s.tap, s.end = P(0, 13.8), P(0, 0), P(0, -stem)
    return s


def beaker(c, x, y, w=5.0, h=5.2, level=0.0, fill=WET, line="muted"):
    """An open glass with its floor at (x, y)."""
    if level:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], closed=True, color=None, fill=fill)
        c.segment((x - w / 2, y + level), (x + w / 2, y + level), color=line, width=0.7)
    c.path([(x - w / 2 - 0.3, y + h + 0.2), (x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x + w / 2 + 0.3, y + h + 0.2)], width=1.0)


def ring(c, x, y, post, floor, top):
    """An iron ring that carries the funnel, on a rod at `post`."""
    c.segment((post, floor), (post, top), color=STEEL, width=2.4)
    c.segment((post, y), (x + 1.9, y), color=STEEL, width=2.0)
