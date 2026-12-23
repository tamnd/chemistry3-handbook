"""Shared by the figures of S2, Chapter 4: the iceberg, the cup with its line, a clear bowl from the side, the balance, a fish.

The iceberg is a flat drawing. One tenth of its area is over the water, and `BERG` holds its points with the water at y = 0."""

import math

import numpy as np
from _s2 import _s1, INK, MATERIALS, PEOPLE, WATER, WATER_EDGE, box, dense, spline, tube

ICE, ICE_LINE = "#F4FBFE", MATERIALS["ice"][1]
SEA, DEEP, MARK = "#8CCBE6", "#5AA7CC", "#D8392F"
PLASTIC, PLASTIC_LINE = "#FFF6D2", "#8A6A1E"


def area(q):
    x, y = np.asarray(q, float).T
    return abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) / 2


def under(q, y=0.0):
    """The part of a shape under the height y."""
    return _s1.below(q, y)


def over(q, y=0.0):
    return _s1.below(np.asarray(q, float) * (1, -1), -y) * (1, -1)


def _float(q, part=0.1):
    """Moves a shape up or down until `part` of its area is over y = 0."""
    q = np.asarray(q, float)
    lo, hi = q[:, 1].min(), q[:, 1].max()
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if area(over(q, m)) > part * area(q) else (lo, m)
    return q - (0, lo)


BERG = _float([(-3.6, 0.1), (-2.3, 0.8), (-1.3, 0.75), (-0.6, 2.0), (0.15, 2.4), (0.8, 1.35), (1.7, 1.05), (2.7, 0.3), (3.7, -0.6), (3.95, -1.8), (3.1, -3.1),
               (1.9, -3.8), (0.9, -4.7), (-0.4, -4.4), (-1.6, -4.2), (-2.9, -3.1), (-3.8, -1.9), (-4.1, -0.7)])


def berg(a, pts=BERG, low=True, wet=0.42):
    """The iceberg on the water line y = 0. Draw the water first. `low` also draws the part that hides, with the water over it."""
    if low:
        u = under(pts)
        a.shape(u, "#DDF1FA", None)
        a.shape(u, SEA, ICE_LINE, 1.4, opacity=wet)
        a.shape(u, "none", ICE_LINE, 1.4)
    t = over(pts)
    a.shape(t, "#FFFFFF", None)
    x0, x1, h = t[:, 0].min(), t[:, 0].max(), t[:, 1].max()
    m = t[:, 0][t[:, 1].argmax()]
    right = sorted([tuple(q) for q in t if q[0] > m + 1e-6 and q[1] > 1e-6], reverse=True)
    a.shape([(m, h), (m + 0.08 * (x1 - x0), 0.5 * h), (m + 0.03 * (x1 - x0), 0.0), (x1, 0.0), *right], "#D3EDF9", None)
    a.shape(t, "none", ICE_LINE, 1.4)


def ice(a, x0, y0, x1, y1, r=0.12, seed=3, taper=0.0):
    """A block of ice from the side. With `taper` it is a little narrower at its foot, as it comes out of a cup."""
    q = box(x0, y0, x1, y1, r)
    m = (x0 + x1) / 2
    a.made(np.stack([m + (q[:, 0] - m) * (1 - taper * (y1 - q[:, 1]) / (y1 - y0)), q[:, 1]], axis=1), "ice", seed=seed)


def floating(x, w, h, top, part=0.09):
    """The outline of a block w wide and h high with its middle at x that floats in water with its top at `top`."""
    return x - w / 2, top - (1 - part) * h, x + w / 2, top + part * h


def cup(a, level=1.2, frozen=False, line=1.2, hill=0.13, tape=False, spill=False):
    """A clear cup of soft plastic from the side, 2 units high, on the line y = 0. Water or ice stands in it up to `level`.
    `line` is the mark. With `tape` the mark is the upper edge of a strip of paper."""
    def half(y):
        return 0.6 + 0.1 * y

    a.shape([(-half(0), 0), (half(0), 0), (half(2), 2), (-half(2), 2)], PLASTIC, None)
    if level:
        x = half(level) - 0.05
        top = [(x, level), (0.5 * x, level + 0.75 * hill), (0, level + hill), (-0.5 * x, level + 0.75 * hill), (-x, level)] if frozen else [(x, level), (-x, level)]
        q = [(-half(0) + 0.05, 0.05), (half(0) - 0.05, 0.05), *(spline(top, closed=False) if frozen else top)]
        if frozen:
            a.made(dense(q, 0.1), "ice", seed=5)
        else:
            a.shape(q, WATER, None)
            a.stroke(top, WATER_EDGE, 2.0, soft=False)
        if spill:
            for s in (-1, 1):
                a.shape(spline([(0.6 * s, 2.02), (0.9 * s, 2.08), (0.95 * s, 1.75), (0.8 * s, 1.72)]), "#D3EDF9", ICE_LINE, 1.2)
    a.stroke([(-half(2), 2), (-half(0), 0), (half(0), 0), (half(2), 2)], PLASTIC_LINE, 1.8, soft=False)
    if line and tape:
        a.shape([(-0.3, line - 0.3), (0.3, line - 0.3), (0.3, line), (-0.3, line)], "#FFFFFF", INK, 1.2)
    if line:
        w = 0.3 if tape else half(line) + 0.16
        a.stroke([(-w, line), (w, line)], MARK, 3.0, soft=False)


def basin(a, w=2.0, h=1.7, level=1.35, things=None):
    """A clear plastic bowl from the side, 2 w units wide, with water up to `level`. `things` draws what is in it."""
    right = np.array([(0, 0), *spline([(0.72 * w, 0.0), (0.9 * w, 0.12 * h), (0.97 * w, 0.45 * h), (w, h)], closed=False)])
    shape = np.array([*right, *(right[::-1] * (-1, 1))])
    a.shape(shape, PLASTIC, None)
    if things:
        things(a)
    u = under(shape * (0.985, 1) + (0, 0.05), level)
    a.shape(u, WATER, None, opacity=0.55)
    a.stroke([(u[:, 0].min(), level), (u[:, 0].max(), level)], WATER_EDGE, 2.0, soft=False)
    a.stroke([*(right[::-1] * (-1, 1)), *right], PLASTIC_LINE, 1.8, soft=False)


def balance(a, tilt=0.0, left=None, right=None, s=0.62):
    """A balance 5 units wide and about 3.4 high on the line y = 0. `tilt` in degrees lets the right side go down."""
    g = math.radians(tilt)
    a.shape(box(-1.0, 0, 1.0, 0.22, 0.08), "#BFC8D2", "#46505C", 1.3)
    a.shape([(-0.16, 0.2), (0.16, 0.2), (0.07, 1.3), (-0.07, 1.3)], "#BFC8D2", "#46505C", 1.3)
    for x, thing in ((-1.75, left), (1.75, right)):
        q = (x * math.cos(g), 1.3 - x * math.sin(g))
        a.stroke([q, (q[0], q[1] + 0.25)], "#46505C", 3.0, soft=False)
        a.shape(box(q[0] - 0.72, q[1] + 0.22, q[0] + 0.72, q[1] + 0.36, 0.07), "#F6D465", "#8A6A1E", 1.3)
        if thing:
            thing(a.sub((q[0], q[1] + 0.36), s))
    d = 1.85
    a.shape(tube([(-d * math.cos(g), 1.3 + d * math.sin(g)), (d * math.cos(g), 1.3 - d * math.sin(g))], 0.16), "#BFC8D2", "#46505C", 1.3)
    a.dot((0, 1.3), 0.13, "#FFFFFF", "#46505C", 1.3)


def fish(a, color="#E98B3A"):
    """A fish that looks to the left, 2 units long, with its middle at (0, 0)."""
    a.shape([(0.6, 0.0), (1.05, 0.38), (0.95, 0.0), (1.05, -0.38)], color, INK, 1.1)
    a.shape(spline([(-1.0, 0.0), (-0.55, 0.34), (0.1, 0.38), (0.7, 0.06), (0.7, -0.06), (0.1, -0.36), (-0.55, -0.34)]), color, INK, 1.2)
    a.stroke([(-0.42, 0.28), (-0.32, 0.0), (-0.42, -0.28)], INK, 1.0)
    a.dot((-0.66, 0.09), 0.06, INK)


def plant(a, h=1.4):
    """A water plant with its foot at (0, 0)."""
    for x, k in ((-0.18, 0.75), (0.0, 1.0), (0.2, 0.66)):
        a.stroke([(x, 0), (x - 0.1, 0.35 * k * h), (x + 0.1, 0.7 * k * h), (x, k * h)], "#2F7D4A", 3.2)


def reach(a, who, side, p, finger=None):
    """An arm of a person (the place that `person` gave back) in front of the table, with the hand at p in centimetres."""
    q = ((p[0] - a.at[0]) / a.s, (p[1] - a.at[1]) / a.s)
    d = math.hypot(q[0] - 0.72 * side, q[1] - 3.62)
    if d > 2.3:
        q = (0.72 * side + (q[0] - 0.72 * side) * 2.3 / d, 3.62 + (q[1] - 3.62) * 2.3 / d)
    if finger:
        f = ((finger[0] - a.at[0]) / a.s, (finger[1] - a.at[1]) / a.s)
        a.shape(tube([q, f], 0.27, 0.22), PEOPLE[who]["skin"], INK, 1.1)
    _s1._arm(a, who, (0.72 * side, 3.62), q, side)


def cups(a, frozen=False, **more):
    """For a pan of the balance: a cup with water, or the same water as ice."""
    cup(a, 1.31 if frozen else 1.2, frozen, None, **more)
