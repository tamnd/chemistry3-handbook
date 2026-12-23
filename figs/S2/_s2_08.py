"""Shared by the figures of S2, Chapter 8: stars of snow and of paper, the farmer Wilson Bentley with his board and his camera, and the
folded paper of the lab. The way an arm grows (GROWTH) is the same in interactive/grow-an-arm/figure.js."""

import math

import numpy as np
from _s2 import INK, PEOPLE, Art, box, dense, oval, spline, tube

from chb.figlib import MAIN

ICE, ICE_EDGE = "#FFFFFF", "#4F9FC4"
NIGHT, NIGHT_LINE = "#24406B", "#152845"
PAPER, PAPER_EDGE = "#FFFFFF", "#7C8AA0"
RED = "#D8392F"
PEOPLE.setdefault("farmer", {"skin": "#EFC49A", "hair": "#5B3A1E", "top": "#6E5138", "legs": "#4A4F58", "shoe": "#2F2621", "s": 1.32})
WARM = {"mai": "#8E4FA3", "sam": "#3E9B5B", "grandfather": "#5B6472"}


# ---------------------------------------------------------------------------------------------- stars
def ray(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def corners(r, n=6, start=90.0, at=(0.0, 0.0)):
    return [(at[0] + ray(r, start + 360 * k / n)[0], at[1] + ray(r, start + 360 * k / n)[1]) for k in range(n)]


def flake(a, arm, n=6, plate=0.0, lost=(), k=None, fill=ICE, edge=ICE_EDGE, rim=0.05, start=90.0, veins=True):
    """A star with n arms round (0, 0). `arm` is a list of (from, to, width, branch): a piece of the arm between two distances from the
    middle, and at its end two branches of this length. The arms in `lost` are missing, and `k` gives an arm its own length."""
    k = k or {}
    parts = []
    for j in range(n):
        if j in lost:
            continue
        deg, m = start + 360 * j / n, k.get(j, 1.0)
        for r0, r1, w, b in arm:
            parts.append((tube([ray(r0 * m, deg), ray(r1 * m, deg)], w), tube([ray(r0 * m, deg), ray(r1 * m, deg)], w + 2 * rim)))
            if b:
                for side in (-60, 60):
                    p = ray(r1 * m - 0.12, deg)
                    q = ray(b * m, deg + side)
                    e = (p[0] + q[0], p[1] + q[1])
                    parts.append((tube([p, e], 0.8 * min(w, 0.16)), tube([p, e], 0.8 * min(w, 0.16) + 2 * rim)))
    if plate:
        parts.append((dense(corners(plate, n, start), 0.2), dense(corners(plate + 1.15 * rim, n, start), 0.2)))
    for _, big in parts:
        a.shape(big, edge, edge, 0.4)
    for small, _ in parts:
        a.shape(small, fill, None)
    if plate and veins:
        a.c.path(a.T(corners(0.62 * plate, n, start)), closed=True, color=edge, width=1.0, layer=MAIN)
        for q in corners(0.62 * plate, n, start):
            a.stroke([(0, 0), q], edge, 0.8)


def hexagon(a, r=1.0, fill=ICE, edge=ICE_EDGE, start=90.0):
    """A plate of ice with six corners."""
    a.shape(corners(r, 6, start), fill, edge, 1.8)
    a.c.path(a.T(corners(0.66 * r, 6, start)), closed=True, color=edge, width=1.0, layer=MAIN)
    a.c.path(a.T(corners(0.3 * r, 6, start)), closed=True, color=edge, width=1.0, layer=MAIN)
    for p, q in zip(corners(0.3 * r, 6, start), corners(0.92 * r, 6, start), strict=True):
        a.stroke([p, q], edge, 0.8)


def pointed(a, n, r=1.0, deep=0.42, fill="#F6C34C", edge="#8A6A1E"):
    """A star with n points, cut from paper."""
    t = [ray(r if j % 2 == 0 else deep * r, 90 + 180 * j / n) for j in range(2 * n)]
    a.shape(dense(t, 0.2), fill, edge, 1.4)


LONG = [(0.0, 0.62, 0.13, 0.26), (0.62, 0.88, 0.12, 0.2), (0.88, 1.15, 0.1, 0.0)]
WIDE = [(0.0, 0.62, 0.3, 0.0), (0.62, 0.66, 0.42, 0.0)]


def grown(ways):
    """The arm of a crystal after three parts of its way, from the middle to the tip: 1 is much water in the air, 0 is less."""
    r, out = 0.28, []
    for much in ways:
        step = 0.32 if much else 0.13
        out.append((r - 0.05, r + step, 0.1 if much else 0.3, 0.3 if much else 0.0))
        r += step
    return out


def snow(a, places, r=0.09):
    """Falling snow, far away: white dots."""
    for x, y in places:
        a.dot((x, y), r, "#FFFFFF", "#9FCFE6", 0.7)


# ---------------------------------------------------------------------------------------------- people
def hat(a, who):
    """A hat of wool on the head of a person."""
    a.shape(spline([(-1.12, 5.62), (-1.05, 6.2), (-0.6, 6.68), (0, 6.82), (0.6, 6.68), (1.05, 6.2), (1.12, 5.62), (0, 5.8)]), WARM[who], INK, 1.2)
    a.shape(tube([(-1.1, 5.66), (0, 5.84), (1.1, 5.66)], 0.36), "#F6D465", INK, 1.1)
    a.dot((0, 6.92), 0.24, "#F6D465", INK, 1.1)


def farmer(a):
    """What makes a person of _s1 the farmer: a hat with a brim, a moustache, a scarf and the buttons of a coat. The picture is no portrait."""
    a.shape(spline([(0, 4.8), (-0.3, 4.86), (-0.55, 4.68), (-0.2, 4.68), (0, 4.72), (0.2, 4.68), (0.55, 4.68), (0.3, 4.86)]), "#5B3A1E", INK, 0.8)
    a.shape(tube([(-0.62, 4.12), (0, 3.96), (0.62, 4.12)], 0.42), "#B5553C", INK, 1.1)
    for y in (3.2, 2.65, 2.1):
        a.dot((0, y), 0.09, "#F1D9A5", INK, 0.8)
    a.shape(spline([(-0.92, 5.72), (-0.9, 6.3), (-0.6, 6.72), (0, 6.62), (0.6, 6.72), (0.9, 6.3), (0.92, 5.72), (0, 5.82)]), "#4B4238", INK, 1.2)
    a.shape(tube([(-1.55, 5.72), (0, 5.84), (1.55, 5.72)], 0.24), "#4B4238", INK, 1.2)


def board(a, star=True, w=1.0):
    """A dark board that is seen a little from above, 2 w units wide, round (0, 0), with a star of snow on it."""
    a.shape([(-w, -0.42 * w), (w, -0.42 * w), (0.78 * w, 0.36 * w), (-0.78 * w, 0.36 * w)], NIGHT, NIGHT_LINE, 1.2)
    a.shape([(-w, -0.42 * w), (w, -0.42 * w), (w, -0.56 * w), (-w, -0.56 * w)], NIGHT_LINE, NIGHT_LINE, 1.0)
    if star:
        t = a.sub(warp=lambda x, y: (x, 0.62 * y))
        for j in range(6):
            t.stroke([(0, 0), ray(0.42 * w, 90 + 60 * j)], "#FFFFFF", 1.7)
            for s in (-35, 35):
                p, q = ray(0.24 * w, 90 + 60 * j), ray(0.42 * w, 90 + 60 * j + s)
                t.stroke([p, q], "#FFFFFF", 1.1)


def camera(a):
    """An old camera of wood with a bellows and a tube of brass, on a stand. The tube points to the left. 3.6 units high."""
    for x in (-0.75, 0.15, 1.05):
        a.stroke([(0.15, 2.3), (x, 0.0)], "#7A4B22", 4.2 * a.size, soft=False)
    a.shape(box(-1.3, 2.18, 1.45, 2.36, 0.04), "#B98A55", "#5B3A1E", 1.2)
    a.shape(box(0.6, 2.36, 1.35, 3.6, 0.05), "#B98A55", "#5B3A1E", 1.3)
    q = [(-0.45, 2.62)]
    for j in range(6):
        x, h = -0.45 + 0.175 * j, 0.36 + 0.032 * j
        q += [(x + 0.09, 2.98 - h - 0.1), (x + 0.175, 2.98 - h)]
    up = [(x, 5.96 - y) for x, y in q[::-1]]
    a.shape([*q, *up], "#3A3F4A", INK, 1.0)
    a.shape(box(-0.62, 2.5, -0.42, 3.46, 0.04), "#B98A55", "#5B3A1E", 1.2)
    a.shape(box(-1.2, 2.84, -0.62, 3.12, 0.05), "#E3B64A", "#7A5A14", 1.2)


# ---------------------------------------------------------------------------------------------- folded paper
def wedge(r, a0, a1):
    """The outline of a piece of a round paper: from the point to the round edge."""
    return [(0.0, 0.0), *[ray(r, t) for t in np.linspace(a0, a1, 12 + int((a1 - a0) / 4))]]


def paper(a, r, a0, a1, layers=1, fill=PAPER, edge=PAPER_EDGE):
    """A piece of round paper, with the edges of the layers behind it."""
    for j in range(layers - 1, 0, -1):
        a.shape(wedge(r + 0.05 * j, a0 - 0.7 * j, a1 + 0.7 * j), "#E8EDF4", edge, 0.8)
    a.shape(wedge(r, a0, a1), fill, edge, 1.4)


def crease(a, p, q):
    """A dashed line where the paper is folded."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = max(2, int(np.linalg.norm(q - p) / 0.2))
    for j in range(n):
        a.stroke([p + (q - p) * (j + 0.2) / n, p + (q - p) * (j + 0.8) / n], "#3F78B5", 1.7)


def bend(a, pts, color="#E08A1E", w=2.6):
    """A bent arrow that shows how the paper goes over."""
    q = spline(pts, closed=False)
    a.stroke(q[:-3], color, w, soft=False)
    e, d = q[-1], q[-1] - q[-5]
    d = d / np.linalg.norm(d)
    m = np.array([-d[1], d[0]])
    s = 0.17
    a.shape([e, e - 1.9 * s * d + s * m, e - 1.9 * s * d - s * m], color, color, 0.8)


def way(a, pts, step=0.42, color=NIGHT, w=2.2):
    """A dashed way with an arrow at its end."""
    q = dense(spline(pts, closed=False), 0.02, closed=False)
    long = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
    for s in np.arange(0, long[-1] - 0.45, step):
        a.stroke(q[(long >= s) & (long <= s + 0.6 * step)], color, w, soft=False)
    bend(a, [q[long >= long[-1] - 0.4][0], q[long >= long[-1] - 0.2][0], q[-1]], color, w)


def scissors(a, open_=24.0):
    """Scissors with the screw at (0, 0). The blades go up, the handles down. 2.6 units long."""
    for t in (-open_ / 2, open_ / 2):
        b = a.sub(turn=t)
        b.shape([(-0.1, -0.3), (0.1, -0.3), (0.09, 0.4), (0.0, 1.5), (-0.09, 0.4)], "#C9D2DC", INK, 1.0)
        b.c.path(b.T(oval((0.0, -0.72), 0.24, 0.42)), closed=True, color=INK, width=5.6 * a.size, layer=MAIN)
        b.c.path(b.T(oval((0.0, -0.72), 0.24, 0.42)), closed=True, color="#3D66A8", width=3.6 * a.size, layer=MAIN)
    a.dot((0, 0), 0.07, "#5B6472", INK, 0.7)


def cut_star(r_in, r_out, n=6, zigzag=False, start=90.0):
    """The outline of the paper star that comes out of one cut from a long side (r_in) to the other one (r_out)."""
    out = []
    half = 180 / n
    line = [(0.0, r_out), (0.32, 0.72 * r_out), (0.4, 0.86 * r_out), (0.66, 0.6 * r_out), (0.74, 0.7 * r_out), (1.0, r_in)] if zigzag else None
    for j in range(n):
        c0 = start + 360 * j / n
        if line:
            out += [ray(r, c0 - half * u) for u, r in line[::-1][:-1]] + [ray(r, c0 + half * u) for u, r in line]
            out.pop()
        else:
            out += [ray(r_out, c0), ray(r_in, c0 + half)]
    return out


__all__ = ["LONG", "NIGHT", "NIGHT_LINE", "PAPER", "PAPER_EDGE", "RED", "WIDE", "Art", "bend", "board", "camera", "corners", "crease", "cut_star", "farmer",
           "flake", "grown", "hat", "hexagon", "oval", "paper", "pointed", "ray", "scissors", "snow", "way", "wedge"]
