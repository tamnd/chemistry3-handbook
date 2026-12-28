"""Shared by the figures of M3, Chapter 2: the spoon, the ten windows into it, the cube of iron in any direction, and a flat model of balls."""

import math

from _m3 import CERAMIC, GREY, LINE, STEEL, rect
from _micro import BORDER, SHADES, cells, clip, starts

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

CEMENT = "#FDE9C8"                                       # a second solid, warm against the greys of iron
WIDTHS = (r"10 cm", r"1 cm", r"1 mm", r"0.1 mm", r"10 µm", r"1 µm", r"100 nm", r"10 nm", r"1 nm", r"0.1 nm")


def spoon(c, x, y, length, colour=LINE, fill="#C9CED6", width=1.2):
    """A spoon that lies level, with the left end of its bowl at (x, y)."""
    s = length / 10

    def half(u):                                         # half of its width at u of 10 cm along it
        if u < 3.4:
            return 1.12 * math.sqrt(max(0, 1 - ((u - 1.7) / 1.72) ** 2)) + 0.16 * max(0, u - 2.4)
        return max(0.17 + 0.2 * math.exp(-(u - 3.4) * 2.2), 0.17 + 0.23 * max(0, (u - 5) / 4.4)) * math.sqrt(max(0, 1 - max(0, (u - 9.5) / 0.5) ** 2))

    us = [1.7 - 1.7 * math.cos(math.pi * i / 60) for i in range(60)] + [3.4 + 6.6 * math.sin(math.pi * i / 120) for i in range(61)]
    c.path([(x + s * u, y + s * half(u)) for u in us] + [(x + s * u, y - s * half(u)) for u in reversed(us)], closed=True,
           color=colour, width=width, fill=fill)
    c.path([(x + s * (1.7 + 1.25 * math.cos(0.1 * k)), y + s * 0.75 * math.sin(0.1 * k)) for k in range(18, 46)], color=colour, width=0.6)


def boxed(poly, w=1.0, h=1.0):
    """The part of a polygon, given in parts of a box, that lies in the box."""
    for a, b, k in ((-1, 0, 0), (1, 0, w), (0, -1, 0), (0, 1, h)):
        poly = clip(poly, a, b, k) if poly else poly
    return poly


def round_(x, y, r, n=72):
    return [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


# the place of the next window in each window, as its lower left corner in parts of the width
NEXT = ((0.0, 0.45), (0.6, 0.42), (0.62, 0.30), (0.42, 0.45), (0.62, 0.66), (0.44, 0.40), (0.37, 0.767), (0.15, 0.55), (0.3115, 0.5485))


def window(c, k, x0, y0, s, small=True):
    """The window number k, from 0 for 10 cm to 9 for 0.1 nm, as a square of the side s."""
    def put(poly, fill, colour=None, width=0.0, layer=FILL):
        poly = boxed(poly)
        if poly:
            c.path([(x0 + s * x, y0 + s * y) for x, y in poly], closed=True, color=colour, width=width, fill=fill, layer=layer)

    def seg(a, b, colour=GREY, width=0.6, layer=FILL):
        c.segment((x0 + s * a[0], y0 + s * a[1]), (x0 + s * b[0], y0 + s * b[1]), color=colour, width=width, layer=layer)

    def inside(a, b):                                    # the part of a straight piece in the box
        t0, t1 = 0.0, 1.0
        for i in (0, 1):
            d = b[i] - a[i]
            if abs(d) < 1e-9:
                if not 0 <= a[i] <= 1:
                    return None
                continue
            u, v = sorted(((0 - a[i]) / d, (1 - a[i]) / d))
            t0, t1 = max(t0, u), min(t1, v)
        return None if t0 >= t1 else tuple((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])) for t in (t0, t1))

    def lattice(cx, cy, angle, gap, keep, colour=GREY, width=0.45):       # rows of atoms as lines
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        for j in range(-60, 61):
            p = (cx - 2 * ca - j * gap * sa, cy - 2 * sa + j * gap * ca)
            line = inside(p, (p[0] + 4 * ca, p[1] + 4 * sa))
            if line:
                n, run = 60, []
                for i in range(n + 1):
                    q = tuple(line[0][m] + (line[1][m] - line[0][m]) * i / n for m in (0, 1))
                    if keep(*q):
                        run.append(q)
                if len(run) > 1:
                    seg(run[0], run[-1], colour, width)

    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    if k == 0:
        put(square, "#FFFFFF")
        spoon(c, x0 + 0.03 * s, y0 + 0.5 * s, 0.94 * s, width=0.9)
    elif k == 1:
        put(square, "#FFFFFF")
        put(round_(0.99, 0.5, 0.69, 120), "#C9CED6", LINE, 1.0)
        put(round_(1.12, 0.5, 0.69, 120), "#D7DBE0")
    elif k == 2:
        put(square, "#D7DBE0")
        for a, b, w in (((-0.1, 0.3), (1.1, 0.62), 0.9), ((0.1, 1.05), (0.72, -0.05), 0.6), ((-0.1, 0.74), (0.6, 0.9), 0.5),
                        ((0.35, 0.05), (1.1, 0.24), 0.5), ((0.55, 1.1), (1.1, 0.72), 0.7), ((-0.1, 0.12), (0.3, 0.02), 0.5)):
            seg(*inside(a, b), LINE, w)
    elif k == 3:
        for i, p in enumerate(cells(starts(24, 1.0, 1.0, seed=8), 1.0, 1.0)):
            put(p, SHADES[i % 7], BORDER, 0.7)
    elif k == 4:
        m = (0.42, 0.44)
        ends = [(-0.3, 0.1), (0.62, -0.6), (0.5, 1.8)]
        put([m, ends[0], (-1, -1), ends[1]], SHADES[0], BORDER, 1.0)
        put([m, ends[1], (2, -1), (2, 2), ends[2]], SHADES[2], BORDER, 1.0)
        put([m, ends[2], (-1, 2), ends[0]], SHADES[3], BORDER, 1.0)
        for x, y, r in ((0.8, 0.3, 0.015), (0.2, 0.7, 0.015), (0.68, 0.71, 0.0075), (0.15, 0.12, 0.012)):
            put(round_(x, y, r, 20), CEMENT, CERAMIC, 0.5)
    elif k == 5:
        put(square, SHADES[2])
        put(round_(0.55, 0.45, 0.075), CEMENT, CERAMIC, 0.9)
    elif k == 6:
        put(square, SHADES[2])
        put(round_(1.1, 0.5, 0.75, 160), CEMENT, CERAMIC, 1.2)
    elif k == 7:
        n = (-0.906, 0.423)

        def side(x, y):
            return (x - 0.5) * n[0] + (y - 0.5) * n[1]

        put(clip(square, *n, 0.5 * (n[0] + n[1])), CEMENT)
        put(clip(square, -n[0], -n[1], -0.5 * (n[0] + n[1])), SHADES[2])
        lattice(0.5, 0.5, 0, 0.0287, lambda x, y: side(x, y) > 0.012)
        lattice(0.5, 0.5, -52, 0.034, lambda x, y: side(x, y) < -0.012, CERAMIC)
        seg(*inside((0.5 - 2 * n[1], 0.5 + 2 * n[0]), (0.5 + 2 * n[1], 0.5 - 2 * n[0])), LINE, 1.0)
    elif k == 8:
        put(square, "#FFFFFF")
        for deep in (1, 0):
            for i in range(-1, 5):
                for j in range(-1, 5):
                    x, y = 0.0745 + 0.287 * (i + deep / 2), 0.0245 + 0.287 * (j + deep / 2)
                    p = boxed(round_(x, y, 0.124, 40))
                    if len(p) > 2:
                        put(p, "#E1E4E9" if deep else "#AEB6C1", GREY, 0.6)
    else:
        put(square, "#F1F3F6")
        for r in range(12, 0, -1):
            put(round_(0.5, 0.5, 0.075 * r, 60), tint("#4B5563", 0.35 + 0.05 * r))
    rect(c, x0, y0, x0 + s, y0 + s, colour="ink", width=1.1, layer=MARK)
    if small and k < 9:
        u, v = NEXT[k]
        rect(c, x0 + s * u, y0 + s * v, x0 + s * (u + 0.1), y0 + s * (v + 0.1), colour="#B91C1C", width=1.1, layer=LABEL)


def turned(p, a, b, g):
    """A place after turns about the three axes, in degrees."""
    x, y, z = p
    a, b, g = (math.radians(v) for v in (a, b, g))
    y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b)
    x, y = x * math.cos(g) - y * math.sin(g), x * math.sin(g) + y * math.cos(g)
    return x, y, z


def iron(c, x, y, s, turn=(20, -30, 0), r=0.11, colour="#4B5563"):
    """The cell of iron with its middle at (x, y) and the edge s: eight corners and one atom in the middle."""
    pts = {q: turned([v - 0.5 for v in q], *turn) for q in [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]}
    far = min(pts, key=lambda q: pts[q][2])
    for q in pts:
        for i in range(3):
            if q[i] == 0:
                w = tuple(1 if m == i else v for m, v in enumerate(q))
                hidden = far in (q, w)
                c.segment((x + s * pts[q][0], y + s * pts[q][1]), (x + s * pts[w][0], y + s * pts[w][1]), color=GREY if hidden else "ink",
                          width=0.7 if hidden else 1.2, dash="dashed" if hidden else "solid", layer=FILL if hidden else MAIN)
    for q in sorted(pts, key=lambda q: pts[q][2]):
        c.circle((x + s * pts[q][0], y + s * pts[q][1]), r * s, fill=tint(colour, 0.45), color=colour, width=0.8, layer=FILL if q == far else MARK)
    c.circle((x, y), r * s, fill=colour, color="ink", width=0.8, layer=MAIN)


def balls(poly, angle, gap, x0=0.0, y0=0.0):
    """The middles of balls that touch, in rows at an angle, inside a polygon that bulges outwards."""
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    out = []
    for i in range(-90, 91):
        for j in range(-90, 91):
            u, v = gap * (i + j / 2), gap * j * math.sqrt(3) / 2
            p = (x0 + u * ca - v * sa, y0 + u * sa + v * ca)
            if all((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0 for a, b in zip(poly, poly[1:] + poly[:1])):
                out.append(p)
    return out


__all__ = ["BACK", "CEMENT", "STEEL", "WIDTHS", "balls", "boxed", "iron", "round_", "spoon", "turned", "window"]
