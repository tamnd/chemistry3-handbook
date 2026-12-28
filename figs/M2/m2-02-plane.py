"""M2, Chapter 2: the figures that live in the plane, from the pentagons to the floor without a repeat."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_02 import (
    AXIS,
    FIRST,
    GREY,
    LIGHT,
    PLANE,
    SECOND,
    foot,
    page,
    penrose,
    sign,
    spots,
    words,
)
from chb.figlib import BACK, FULL, figure, tint

SOFT = "#B9DAD6"


@figure("m2-02-pentagons-leave-gaps", size=(FULL, 2.0), kind="drawing",
        alt="Three groups of tiles round one point. Three pentagons leave a gap of 36 degrees. Three hexagons fill the round. Two octagons leave "
            "a place of 90 degrees with a dashed square in it.")
def tiles(c):
    page(c, FULL, 2.0)
    for (x, y), n, many, side, start, gap in (((2.3, 2.85), 5, 3, 1.05, 108, "36°"), ((6.75, 2.85), 6, 3, 0.95, 90, ""), ((11.0, 2.35), 8, 2, 0.8, 90, "90°")):
        wide = 180 - 360 / n
        for k in range(many):
            a = start + gap_half(n, many) + k * wide
            pts, p, d = [(x, y)], np.array([x, y]), a
            for _ in range(n - 1):
                p = p + side * np.array([math.cos(math.radians(d)), math.sin(math.radians(d))])
                pts.append(tuple(p))
                d += 360 / n
            c.path(pts, closed=True, fill=SOFT, color="ink", width=0.9)
        if gap:
            h = gap_half(n, many)
            c.arc((x, y), 0.55 if n == 5 else 0.4, start - h, start + h, color=AXIS, width=1.3)
            if n == 5:
                words(c, x, y + 1.35, gap, colour=AXIS)
            else:
                c.path([(x, y), (x + side * 0.7071, y + side * 0.7071), (x, y + side * 1.4142), (x - side * 0.7071, y + side * 0.7071)], closed=True, color=AXIS, width=1.0, dash="dashed")
                words(c, x, y + 0.66, gap, colour=AXIS)
        c.circle((x, y), 0.06, fill="ink", color=None)
    for x, t in ((2.3, "3 × 108° = 324°"), (6.75, "3 × 120° = 360°"), (11.0, "2 × 135° = 270°")):
        words(c, x, 0.25, t)


def gap_half(n, many):
    """Half of the angle that is left when `many` corners of a regular polygon with n corners meet."""
    return (360 - many * (180 - 360 / n)) / 2


def leaf(c, at, size, colour, light=0.0):
    """A leaf with a bent stalk, without any symmetry. Its tip is at size (0.62, 0.34), and the end of the stalk at (-0.42, -0.30)."""
    t = np.linspace(0, 1, 20)
    def curve(p, q, r, s):
        return [tuple((1 - u) ** 3 * np.array(p) + 3 * u * (1 - u) ** 2 * np.array(q) + 3 * u * u * (1 - u) * np.array(r) + u ** 3 * np.array(s)) for u in t]
    def on(pts):
        return [(at[0] + size * x, at[1] + size * y) for x, y in pts]
    fill = tint(colour, light) if light else colour
    c.path(on(curve((-0.42, -0.30), (-0.35, -0.12), (-0.25, -0.1), (-0.1, -0.05))), color=fill, width=1.5, layer=BACK)
    c.path(on(curve((-0.1, -0.05), (-0.05, 0.38), (0.3, 0.42), (0.62, 0.34)) + curve((0.62, 0.34), (0.5, 0.05), (0.2, -0.18), (-0.1, -0.05))), closed=True, fill=fill, color=None, layer=BACK)


@figure("m2-02-net-under-a-pattern", size=(FULL, 2.3), kind="drawing",
        alt="Three times the same pattern of leaves on slanted rows. On it lies a net: with its points on the tips of the leaves, on the ends of "
            "the stalks, and in the empty space between the leaves.")
def net(c):
    page(c, FULL, 2.3)
    a, b, size = np.array([1.28, 0.0]), np.array([0.42, 1.12]), 0.78
    grid = [(i, j) for i in range(-4, 7) for j in range(-2, 7)]
    for k, (move, name) in enumerate((((0.62, 0.34), "on the tips"), ((-0.42, -0.30), "on the stalks"), ((-0.15, 0.62), "between the leaves"))):
        x, X, y, Y = 0.15 + 4.5 * k, 4.3 + 4.5 * k, 0.75, 5.7
        zero = np.array([x + 0.55, 1.25])
        for i, j in grid:
            p = zero + i * a + j * b
            if x + 0.36 < p[0] < X - 0.52 and y + 0.26 < p[1] < Y - 0.34:
                leaf(c, p, size, SOFT)
        off = zero + size * np.array(move)
        def at(i, j, off=off):
            return off + i * a + j * b
        for i, j in grid:
            p = at(i, j)
            for q in (at(i + 1, j), at(i, j + 1)):
                on = [p + u * (q - p) for u in np.linspace(0, 1, 60) if x < (p + u * (q - p))[0] < X and y < (p + u * (q - p))[1] < Y]
                if len(on) > 1:
                    c.segment(tuple(on[0]), tuple(on[-1]), color=AXIS, width=0.9)
            if x + 0.05 < p[0] < X - 0.05 and y + 0.05 < p[1] < Y - 0.05:
                c.circle(tuple(p), 0.075, fill=AXIS, color=None)
        c.rounded_rect(x, y, X, Y, 0.02, color=GREY, width=0.6)
        words(c, (x + X) / 2, 0.35, name)


@figure("m2-02-check-which-turn", size=(FULL, 2.5), kind="drawing",
        alt="A pattern of small wheels. Each wheel has three bent arms, and the wheels stand on a net of triangles with equal sides.")
def turn(c):
    page(c, FULL, 2.5)
    step = 1.75
    for j in range(4):
        for i in range(8):
            x, y = 1.15 + step * (i + 0.5 * (j % 2)), 0.9 + step * math.sqrt(3) / 2 * j
            if x > 12.8:
                continue
            for k in range(3):
                w = math.radians(90 + 120 * k)
                arm = [(x + 0.66 * u * math.cos(w - 0.9 * u * u), y + 0.66 * u * math.sin(w - 0.9 * u * u)) for u in np.linspace(0, 1, 14)]
                c.path(arm, color=FIRST, width=2.6)
                c.circle(arm[-1], 0.13, fill=SECOND, color=None)
            c.circle((x, y), 0.12, fill=FIRST, color=None)


@figure("m2-02-glide-like-footprints", size=(FULL, 1.9), kind="drawing",
        alt="Footprints along a dashed line. Left and right feet stand in turn on the two sides. An arrow shows the push by half of the repeat, and "
            "a longer one the whole repeat after two steps.")
def steps(c):
    page(c, FULL, 1.9)
    step, y = 2.05, 2.75
    c.segment((0.2, y), (13.2, y), color=PLANE, width=1.4, dash="dashed")
    for k in range(6):
        side = 1 if k % 2 == 0 else -1
        foot(c, (1.35 + step * k, y + 0.62 * side), side, size=1.3, colour=FIRST if side > 0 else SECOND)
    top, low = 4.15, 1.05
    c.path([(1.35, top), (1.35 + 2 * step, top)], color="ink", width=1.1, arrow="<->")
    words(c, 1.35 + step, top + 0.32, "one repeat")
    for x in (1.35, 1.35 + 2 * step):
        c.segment((x, top - 0.2), (x, top + 0.2), color=GREY, width=0.6)
    c.path([(1.35, low), (1.35 + step, low)], color=PLANE, width=1.3, arrow="->")
    words(c, 1.35 + step / 2, low - 0.4, "push by one half", colour=PLANE)
    words(c, 13.1, y - 0.85 - 0.6, "mirror", pos="left", colour=PLANE)
    c.path([(12.55, y - 1.15), (12.55, y - 0.12)], color=PLANE, width=0.9, arrow="->")


@figure("m2-02-centred-in-disguise", size=(FULL, 2.7), kind="drawing",
        alt="Left: a net with large squares and a point in the middle of each. A smaller square, turned by 45 degrees, joins the same points. Right: "
            "two boxes with a square floor and a point on each face, and inside them a smaller box with a point in its centre.")
def disguise(c):
    page(c, FULL, 2.7)
    x0, y0, a = 0.75, 1.35, 1.85
    for i in range(3):
        c.segment((x0 + a * i, y0), (x0 + a * i, y0 + 2 * a), color=LIGHT, width=1.0)
        c.segment((x0, y0 + a * i), (x0 + 2 * a, y0 + a * i), color=LIGHT, width=1.0)
    c.path([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], closed=True, color=GREY, width=2.0)
    mid = (x0 + a, y0 + a)
    c.path([mid, (mid[0] + a / 2, mid[1] - a / 2), (mid[0] + a, mid[1]), (mid[0] + a / 2, mid[1] + a / 2)], closed=True, color=FIRST, width=2.0, fill=tint(FIRST, 0.8))
    for i in range(3):
        for j in range(3):
            c.circle((x0 + a * i, y0 + a * j), 0.09, fill="ink", color=None)
            if i < 2 and j < 2:
                c.circle((x0 + a * (i + 0.5), y0 + a * (j + 0.5)), 0.09, fill="ink", color=None)
    c.label((x0 + a / 2, y0 - 0.28), "a", pos="center")
    c.label((mid[0] + a + 0.12, mid[1] + 0.32 * a), r"0.707\,a", pos="right", color=FIRST, gap=0)
    words(c, x0 + a, 0.35, "C is a smaller P")
    # the box with points on its faces, seen from the front and a little from above
    w, h, X, Y = 2.05, 2.75, 6.75, 1.5
    dx, dy = 0.85, 0.62
    def at(i, j, k):
        return (X + w * i + dx * j, Y + h * k + dy * j)
    for box in (0, 1):
        for p, q in (((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((0, 1, 0), (1, 1, 0)), ((0, 0, 0), (0, 1, 0))):
            for k in (0, 1):
                back = k == 0 and (p[1] == 1 or q == (0, 1, 0))
                c.segment(at(p[0] + box, p[1], k), at(q[0] + box, q[1], k), color=GREY, width=0.7 if back else 1.1, dash="dashed" if back else "solid")
        for i, j in ((0, 0), (1, 0), (1, 1), (0, 1)):
            back = j == 1 and i + box < 2
            c.segment(at(i + box, j, 0), at(i + box, j, 1), color=GREY, width=0.7 if back else 1.1, dash="dashed" if back else "solid")
    inner = [(1, 0), (1.5, 0.5), (1, 1), (0.5, 0.5)]
    for k in (0, 1):
        c.path([at(i, j, k) for i, j in inner], closed=True, color=FIRST, width=2.0, fill=tint(FIRST, 0.8) if k == 0 else None, opacity=0.7 if k == 0 else None)
    for i, j in inner:
        c.segment(at(i, j, 0), at(i, j, 1), color=FIRST, width=2.0)
    for i in range(3):
        for j in (0, 1):
            for k in (0, 1):
                c.circle(at(i, j, k), 0.08, fill="ink", color=None)
    for i in range(2):
        for p in ((i + 0.5, 0.5, 0), (i + 0.5, 0.5, 1), (i + 0.5, 0, 0.5), (i + 0.5, 1, 0.5)):
            c.circle(at(*p), 0.08, fill="ink", color=None)
    for i in (0, 2):
        c.circle(at(i, 0.5, 0.5), 0.08, fill="ink", color=None)
    c.circle(at(1, 0.5, 0.5), 0.13, fill=AXIS, color="ink", width=0.6)
    words(c, X + w + dx / 2, 0.35, "F with a square floor is a smaller I")


@figure("m2-02-special-and-general", size=(FULL, 2.2), kind="drawing",
        alt="Three times a cross of four mirror lines. First with eight balls off the lines, then with four balls on two of the lines, then with one "
            "ball in the middle.")
def special(c):
    page(c, FULL, 2.2)
    for k, (r, w, name, sums) in enumerate(((1.45, 20, "general place", "8 × 1 = 8"), (1.35, 0, "on a mirror", "4 × 2 = 8"), (0.0, 0, "on the axis", "1 × 8 = 8"))):
        x, y = 2.25 + 4.5 * k, 3.3
        for q in range(4):
            u = np.array([math.cos(math.radians(45 * q)), math.sin(math.radians(45 * q))]) * 1.85
            c.segment((x - u[0], y - u[1]), (x + u[0], y + u[1]), color=PLANE, width=1.0)
        sign(c, (x, y), 4, 0.15) if r else None
        seen = {tuple(np.round((r * math.cos(math.radians(s * w + 90 * q)), r * math.sin(math.radians(s * w + 90 * q))), 6) + 0.0) for q in range(4) for s in (1, -1)}
        assert len(seen) == (8, 4, 1)[k]
        for p in sorted(seen):
            c.circle((x + p[0], y + p[1]), 0.2, fill=SECOND, color="ink", width=0.7)
        words(c, x, 0.9, name)
        words(c, x, 0.4, sums, colour="mutedtext")


@figure("m2-02-problem-hidden-glide", size=(FULL, 2.3), kind="drawing",
        alt="Rows of a small sign like a flag on a pole. In each second row the flags stand on their heads and are moved along by half of the "
            "distance between two flags.")
def hidden(c):
    page(c, FULL, 2.3)
    step, rise = 2.5, 2.6
    def flag(x, y, s):
        c.path([(x, y), (x, y + 0.85 * s)], color=FIRST, width=2.2)
        c.path([(x, y + 0.85 * s), (x + 0.62, y + 0.66 * s), (x, y + 0.42 * s)], closed=True, fill=SECOND, color=None)
    for j in range(2):
        for i in range(5):
            x = 0.75 + step * i
            flag(x, 0.55 + 1.35 + rise * j, 1)
            if x + step / 2 < 13:
                flag(x + step / 2, 0.55 + 0.85 + rise * j, -1)


@figure("m2-02-order-without-repeat", size=(FULL, 3.0), kind="drawing",
        alt="Left: a round piece of a floor of thick and thin rhombs, with the symmetry of a wheel of five or ten but no repeat. Right: a dark "
            "screen with bright points in rings, and one ring of ten marked.")
def floor(c):
    page(c, FULL, 3.0)
    tiles, corners = penrose(5)
    keep, r = 6.3, 3.1 / 6.9
    for thick, t in tiles:
        if max(math.hypot(*p) for p in t) < keep + 0.6:
            c.path([(3.3 + r * x, 4.0 + r * y) for x, y in t], closed=True, fill=FIRST if thick else "#F3C77B", color="#FFFFFF", width=0.6)
    X, Y, R = 10.1, 4.0, 3.1
    c.rounded_rect(X - R, Y - R, X + R, Y + R, 0.1, fill="#111827", color=None)
    got = spots(corners, 1.42, 0.03)
    for (x, y), s in got:
        c.circle((X + R / 1.45 * x, Y + R / 1.45 * y), 0.025 + 0.13 * math.sqrt(s), n=24, fill="#FDE68A", color=None)
    far = {}
    for (x, y), s in got:
        if s < 0.9:
            far.setdefault(round(math.hypot(x, y), 1), []).append((s, math.hypot(x, y)))
    best = max((q for q in far if len(far[q]) == 10), key=lambda q: sum(t for t, _ in far[q]))
    best = sum(t for _, t in far[best]) / 10
    c.circle((X, Y), R / 1.45 * best, n=80, color="#FB7185", width=1.0, dash="dashed")
    words(c, 3.3, 0.4, "the floor")
    words(c, X, 0.4, "its bright points")

