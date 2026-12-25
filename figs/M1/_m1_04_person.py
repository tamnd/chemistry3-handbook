"""A person at a fume hood, for the supervised page of M1, Chapter 4. The drawing is the one of F2, Chapter 3 (figs/F2/_f2_03.py)."""

import math

from chb.figlib import tint

GLOVE = "#2F6F9F"        # the outside of a glove
GOOD = "#3E7D4F"         # what stops it
SKIN = "#C98F62"
STEEL = "#5F6B78"
GLASS = "#3B78A8"


def spline(pts, n=8, closed=False):
    """A smooth line through the points (Catmull-Rom)."""
    k = len(pts)
    out = []
    for i in range(k if closed else k - 1):
        p0, p1, p2, p3 = (pts[j % k] if closed else pts[min(max(j, 0), k - 1)] for j in (i - 1, i, i + 1, i + 2))
        for m in range(n):
            t = m / n
            out.append(tuple(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3)
                             for a, b, d, e in zip(p0, p1, p2, p3, strict=True)))
    if not closed:
        out.append(tuple(pts[-1]))
    return out


def place(pts, at, size=1.0, angle=0.0, flip=False):
    a = math.radians(angle)
    out = []
    for u, v in pts:
        u = -u if flip else u
        out.append((at[0] + size * (u * math.cos(a) - v * math.sin(a)), at[1] + size * (u * math.sin(a) + v * math.cos(a))))
    return out


def _capsule(p, q, r1, r2):
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    n = 9
    return ([(p[0] + r1 * math.cos(a + math.pi / 2 + math.pi * i / n), p[1] + r1 * math.sin(a + math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
            + [(q[0] + r2 * math.cos(a - math.pi / 2 + math.pi * i / n), q[1] + r2 * math.sin(a - math.pi / 2 + math.pi * i / n)) for i in range(n + 1)])


def limbs(c, parts, at, size=1.0, angle=0.0, flip=False, fill="white", edge="ink", w=0.022):
    """Fingers, a palm and an arm as one shape: each part is (p, q, r1, r2)."""
    for p, q, r1, r2 in parts:
        c.polygon(place(_capsule(p, q, r1 + w, r2 + w), at, size, angle, flip), fill=edge, color=None)
    for p, q, r1, r2 in parts:
        c.polygon(place(_capsule(p, q, r1, r2), at, size, angle, flip), fill=fill, color=None)


def glove_colours(k=0.35):
    return {"fill": tint(GLOVE, k), "edge": GLOVE}
FACE = [(-0.62, -0.75), (-0.6, -0.3), (-0.72, 0.1), (-0.74, 0.55), (-0.5, 0.98), (0.0, 1.12), (0.44, 0.95), (0.6, 0.6), (0.6, 0.42), (0.585, 0.33),
        (0.7, 0.12), (0.83, -0.04), (0.78, -0.12), (0.63, -0.14), (0.7, -0.27), (0.66, -0.35), (0.69, -0.45), (0.6, -0.55), (0.6, -0.72), (0.42, -0.85),
        (0.12, -0.75), (0.08, -1.15)]


def head(c, at, size=1.0, hair=True):
    """A head from the side that looks to the right. The nose is 0.83 to the right of `at`, the eye is at EYE."""
    pts = [*spline(FACE, 6), (-0.62, -1.15)]
    c.polygon(place(pts, at, size), fill=tint(SKIN, 0.78), color="ink", width=0.9)
    if hair:
        h = spline([(-0.7, -0.25), (-0.78, 0.15), (-0.78, 0.6), (-0.52, 1.03), (0.0, 1.18), (0.46, 0.99), (0.56, 0.78), (0.2, 0.72), (-0.08, 0.45), (-0.2, 0.2),
                    (-0.3, -0.1), (-0.5, -0.3)], 6, closed=True)
        c.polygon(place(h, at, size), fill=tint(STEEL, 0.35), color=STEEL, width=0.6)
    c.path(place(spline([(-0.12, 0.2), (-0.02, 0.28), (0.04, 0.14), (-0.02, -0.02), (-0.1, -0.06)], 5), at, size), width=0.8)
    c.polygon(place(spline([(0.34, 0.27), (0.46, 0.36), (0.565, 0.3), (0.55, 0.22), (0.45, 0.19)], 5, closed=True), at, size), fill="white", width=0.7)
    c.circle(place([(0.52, 0.27)], at, size)[0], 0.055 * size, fill="ink", color=None)
    c.path(place([(0.33, 0.47), (0.45, 0.53), (0.57, 0.49)], at, size), width=1.2, color=STEEL)


def goggles(c, at, size=1.0):
    c.path(place([(0.33, 0.36), (-0.3, 0.44), (-0.77, 0.4)], at, size), color=GOOD, width=2.4)
    c.polygon(place(spline([(0.35, 0.02), (0.31, 0.3), (0.37, 0.62), (0.6, 0.62), (0.86, 0.56), (0.9, 0.3), (0.84, 0.06), (0.62, 0.02)], 5, closed=True), at, size),
              fill=tint(GOOD, 0.78), color=GOOD, width=1.3)
    c.path(place([(0.84, 0.52), (0.88, 0.3), (0.83, 0.1)], at, size), color=GLASS, width=2.2)
    c.circle(place([(0.55, 0.28)], at, size)[0], 0.06 * size, fill="ink", color=None)
HOOD_H = 4.5
AIR = "#3B78A8"


def hood(c, at, size=1.0, sash=1.7, slots=(True, True), duct=0.9):
    """A fume hood in section. `sash` is the height of the opening; a slot that is False is not drawn as free."""
    def p(pts):
        return place(pts, at, size)

    c.polygon(p([(0, 0), (3.2, 0), (3.2, HOOD_H), (0, HOOD_H)]), fill=tint(AIR, 0.93), color=None)
    c.path(p([(0, 2.55), (0, HOOD_H), (2.2, HOOD_H), (2.2, HOOD_H + duct)]), width=1.3)
    c.path(p([(2.85, HOOD_H + duct), (2.85, HOOD_H), (3.2, HOOD_H), (3.2, -0.12)]), width=1.3)
    c.polygon(p([(-0.12, -0.22), (3.2, -0.22), (3.2, 0), (-0.02, 0), (-0.12, -0.08)]), fill=tint(STEEL, 0.45), color="ink", width=0.8)
    c.path(p([(2.62, 0.38), (2.62, 3.3), (1.75, 4.1)]), color=STEEL, width=2.2)
    c.path(p([(0.09, sash), (0.09, min(sash + 2.35, HOOD_H - 0.08))]), color=GLASS, width=2.6)
    c.path(p([(-0.06, sash), (0.2, sash)]), color="ink", width=1.8)


def person(c, at, size=1.0, reach=None, lean=0.0, safe=True):
    """The upper half of a person at a bench who looks to the right: the shoulder is at `at`. `reach` is where the glove ends, in units from the shoulder."""
    coat = {"fill": "white", "edge": "ink"}
    h = (at[0] - 0.02 * size + 0.35 * lean * size, at[1] + 0.8 * size)
    head(c, h, 0.52 * size)
    if safe:
        goggles(c, h, 0.52 * size)
    c.polygon(place([(-0.55 - lean, -2.5), (0.3 - lean, -2.5), (0.36 - 0.5 * lean, -1.0), (0.34, -0.1), (0.2, 0.16), (-0.4, 0.16), (-0.56, -0.15), (-0.55 - 0.5 * lean, -1.0)], at, size),
              fill="white", color="ink", width=0.9)
    if reach:
        ex, ey = 0.5 * reach[0] - 0.12, 0.5 * reach[1] - 0.3
        a = math.atan2(reach[1] - ey, reach[0] - ex)
        limbs(c, [((reach[0] - 0.4 * math.cos(a), reach[1] - 0.4 * math.sin(a)), reach, 0.12, 0.1)], at, size, **glove_colours())
        limbs(c, [((-0.1, -0.2), (ex, ey), 0.23, 0.19), ((ex, ey), (reach[0] - 0.42 * math.cos(a), reach[1] - 0.42 * math.sin(a)), 0.19, 0.15)], at, size, **coat)
