"""Shared by the figures of F2, Chapter 3: heads with eye protection, gloved hands, drops and arrows.

A drawing is in centimetres of its own page unless its program says so.
"""

import math

from chb.figlib import tint

GLOVE = "#2F6F9F"        # the outside of a glove
INSIDE = "#A9CBE3"       # the inside of a glove
LIQUID = "#B3471B"       # a liquid that should not get through, and its way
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


FINGERS = [((-0.27, 0.8), (-0.36, 1.5), 0.115, 0.1), ((-0.08, 0.85), (-0.1, 1.68), 0.12, 0.1), ((0.12, 0.85), (0.16, 1.57), 0.115, 0.1),
           ((0.3, 0.72), (0.42, 1.27), 0.1, 0.085)]
THUMB = [((-0.2, 0.25), (-0.55, 0.66), 0.17, 0.12), ((-0.55, 0.66), (-0.66, 0.98), 0.12, 0.1)]
PALM = [((0, 0.12), (0, 0.62), 0.3, 0.41)]
ARM = [((0, -0.9), (0, 0.12), 0.27, 0.25)]


def glove_colours(k=0.35):
    return {"fill": tint(GLOVE, k), "edge": GLOVE}


def skin_colours():
    return {"fill": tint(SKIN, 0.6), "edge": SKIN}


def cuff(c, at, size, angle, flip, dark):
    """The straight end of a glove round the wrist."""
    c.polygon(place([(-0.31, -0.5), (0.31, -0.5), (0.31, 0.15), (-0.31, 0.15)], at, size, angle, flip), fill=tint(GLOVE, dark), color=GLOVE, width=1.0)


def open_hand(c, at, size=1.0, angle=0.0, flip=False, gloved=True, arm=0.9, dark=0.35):
    """An open hand from the back or the palm, fingers up. The wrist is at `at`; the arm goes down."""
    limbs(c, [((0, -arm), (0, 0.12), 0.27, 0.25)], at, size, angle, flip, **skin_colours())
    look = glove_colours(dark) if gloved else skin_colours()
    if gloved:
        cuff(c, at, size, angle, flip, dark)
    limbs(c, PALM + THUMB + FINGERS, at, size, angle, flip, **look)


def pinch_hand(c, at, size=1.0, angle=0.0, flip=False, gloved=True, arm=1.2, dark=0.35):
    """A hand that pinches with finger and thumb at `at`. The arm goes away in the direction `angle`."""
    limbs(c, [((1.5, 0.12), (1.5 + arm, 0.12), 0.24, 0.27)], at, size, angle, flip, **skin_colours())
    look = glove_colours(dark) if gloved else skin_colours()
    parts = [((1.05, 0.12), (1.45, 0.12), 0.36, 0.28), ((1.0, -0.12), (0.74, -0.22), 0.1, 0.1), ((1.1, -0.2), (0.9, -0.36), 0.1, 0.1),
             ((0.95, 0.36), (0.5, 0.4), 0.12, 0.1), ((0.5, 0.4), (0.06, 0.07), 0.1, 0.075), ((1.05, 0.0), (0.5, -0.06), 0.13, 0.1), ((0.5, -0.06), (0.06, -0.06), 0.1, 0.075)]
    if gloved:
        parts.append(((1.45, 0.12), (1.72, 0.12), 0.29, 0.29))
    limbs(c, parts, at, size, angle, flip, **look)


def fist(c, at, size=1.0, angle=0.0, flip=False, gloved=True, arm=0.9, dark=0.35):
    """A closed hand, wrist at `at`, arm down."""
    limbs(c, [((0, -arm), (0, 0.12), 0.27, 0.25)], at, size, angle, flip, **skin_colours())
    look = glove_colours(dark) if gloved else skin_colours()
    if gloved:
        cuff(c, at, size, angle, flip, dark)
    limbs(c, [((0, 0.12), (0, 0.45), 0.3, 0.4)], at, size, angle, flip, **look)
    for i in range(4):
        limbs(c, [((-0.3 + 0.2 * i, 0.9), (-0.3 + 0.2 * i, 0.55), 0.105, 0.1)], at, size, angle, flip, **look)
    limbs(c, [((-0.38, 0.32), (0.12, 0.42), 0.13, 0.1)], at, size, angle, flip, **look)


def drop(c, at, r=0.12, colour=LIQUID, angle=0.0):
    """A falling drop, its point away from the direction of its fall. angle 0 falls down."""
    pts = [(r * math.sin(t), -r * math.cos(t)) for t in [math.radians(-115 + 230 * i / 16) for i in range(17)]]
    c.polygon(place(pts + [(0, 2.1 * r)], at, 1.0, angle), fill=tint(colour, 0.35), color=colour, width=0.7)


def way(c, pts, blocked=False, colour=LIQUID, width=1.1):
    """The way of a drop: an arrow that arrives, or one that ends at a bar."""
    if not blocked:
        c.path(pts, color=colour, width=width, arrow="->")
        return
    c.path(pts, color=GOOD, width=width, dash="dashed")
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    d = math.hypot(x1 - x0, y1 - y0)
    n = (-(y1 - y0) / d * 0.15, (x1 - x0) / d * 0.15)
    c.segment((x1 - n[0], y1 - n[1]), (x1 + n[0], y1 + n[1]), color=GOOD, width=2.0)


FACE = [(-0.62, -0.75), (-0.6, -0.3), (-0.72, 0.1), (-0.74, 0.55), (-0.5, 0.98), (0.0, 1.12), (0.44, 0.95), (0.6, 0.6), (0.6, 0.42), (0.585, 0.33),
        (0.7, 0.12), (0.83, -0.04), (0.78, -0.12), (0.63, -0.14), (0.7, -0.27), (0.66, -0.35), (0.69, -0.45), (0.6, -0.55), (0.6, -0.72), (0.42, -0.85),
        (0.12, -0.75), (0.08, -1.15)]
EYE = (0.46, 0.27)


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


def safety_glasses(c, at, size=1.0):
    c.path(place([(0.72, 0.4), (0.0, 0.33), (-0.08, 0.2)], at, size), color=GOOD, width=1.8)
    c.polygon(place([(0.36, 0.42), (0.74, 0.46), (0.74, 0.12), (0.36, 0.16)], at, size), fill=tint(GOOD, 0.8), color=GOOD, width=1.1)
    c.path(place([(0.73, 0.5), (0.79, 0.3), (0.74, 0.06)], at, size), color=GLASS, width=2.2)
    c.circle(place([(0.52, 0.27)], at, size)[0], 0.05 * size, fill="ink", color=None)


def own_glasses(c, at, size=1.0):
    c.path(place([(0.72, 0.36), (0.0, 0.33), (-0.08, 0.2)], at, size), color="ink", width=1.0)
    c.path(place([(0.72, 0.42), (0.76, 0.28), (0.72, 0.12)], at, size), color=GLASS, width=1.8)


def shield(c, at, size=1.0):
    c.path(place([(-0.76, 0.72), (0.0, 0.9), (0.62, 0.86)], at, size), color=GOOD, width=3.0)
    c.path(place(spline([(0.62, 0.94), (1.08, 0.72), (1.22, 0.2), (1.2, -0.4), (1.08, -0.95)], 6), at, size), color=GLASS, width=2.4)


def beaker(c, x, y, w=1.0, h=1.1, level=0.5, colour=LIQUID):
    if level:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], fill=tint(colour, 0.6), color=None)
        c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color=colour, width=0.8)
    c.path([(x - w / 2 - 0.08, y + h + 0.05), (x - w / 2, y + h - 0.05), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.0)


def clock(c, at, r, share, words):
    """A round clock with a share of its turn filled in, and words under it."""
    c.circle(at, r, fill="white", width=0.9)
    if share:
        pts = [at] + [(at[0] + 0.86 * r * math.sin(2 * math.pi * share * i / 30), at[1] + 0.86 * r * math.cos(2 * math.pi * share * i / 30)) for i in range(31)]
        c.polygon(pts, fill=tint(LIQUID, 0.55), color=None)
    c.segment(at, (at[0] + 0.8 * r * math.sin(2 * math.pi * share), at[1] + 0.8 * r * math.cos(2 * math.pi * share)), color=LIQUID, width=1.4)
    for i in range(12):
        a = 2 * math.pi * i / 12
        c.segment((at[0] + 0.88 * r * math.sin(a), at[1] + 0.88 * r * math.cos(a)), (at[0] + r * math.sin(a), at[1] + r * math.cos(a)), width=0.6)
    c.text((at[0], at[1] - r), words, pos="below", gap=3)


# The hood, cut from front to back. One unit is about 0.26 m: the opening is at x = 0, the back wall at x = 3.2, the floor at y = 0.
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


def air(c, at, size, pts, colour=AIR, width=0.9, arrow="->"):
    c.path(place(spline(pts, 7), at, size), color=colour, width=width, arrow=arrow)


def stream(c, at, size, sash=1.7, width=0.9):
    """The way of the air in a hood that works."""
    air(c, at, size, [(-2.4, 0.35), (0, 0.3), (1.4, 0.24), (2.5, 0.18), (2.9, 0.5), (2.92, 2.4), (2.75, 4.2), (2.6, 5.1)], width=width)
    air(c, at, size, [(-2.4, 0.95 * sash), (-1.0, 0.8 * sash), (0.4, 0.75 * sash), (1.2, 1.7), (1.55, 3.0), (1.6, 3.9), (1.95, 4.25), (2.4, 4.5), (2.42, 5.1)], width=width)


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


def bottle(c, at, w=0.34, h=0.8, colour=LIQUID, level=0.6):
    x, y = at
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h * 0.66), (x - w / 2, y + level * h * 0.66)], fill=tint(colour, 0.55), color=None)
    c.path([(x - w / 5, y + h), (x - w / 5, y + 0.78 * h), (x - w / 2, y + 0.62 * h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.62 * h), (x + w / 5, y + 0.78 * h), (x + w / 5, y + h)],
           closed=True, width=0.9)


def flask(c, at, w=0.7, h=0.75, colour=LIQUID):
    x, y = at
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + 0.32 * w, y + 0.3 * h), (x - 0.32 * w, y + 0.3 * h)], fill=tint(colour, 0.5), color=None)
    c.path([(x - 0.13 * w, y + h), (x - 0.13 * w, y + 0.62 * h), (x - w / 2, y), (x + w / 2, y), (x + 0.13 * w, y + 0.62 * h), (x + 0.13 * w, y + h)], width=0.9)


def vapour(c, at, pts, r=0.045, colour=LIQUID):
    for x, y in pts:
        c.circle((at[0] + x, at[1] + y), r, fill=colour, color=None)
