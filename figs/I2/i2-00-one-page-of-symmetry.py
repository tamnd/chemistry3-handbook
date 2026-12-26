"""I2, A little symmetry, fig:i2-one-page. Five operations of an octahedron with six equal ligands. The shape is ideal."""

import math

from _i2 import STRUT, page
from _i2_04 import seen
from chb.figlib import FULL, figure, tint

SIX = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
AXIS, PLANE, BALL = "#7C3AED", "#B45309", "#1D4ED8"
TURN, TILT, S = 28.0, 20.0, 0.86
H, T = math.sqrt(0.5), math.sqrt(1 / 3)


def on(o, p, k=S):
    x, y, z = seen(p, TURN, TILT)
    return (o[0] + k * x * (1 + 0.1 * z), o[1] + k * y * (1 + 0.1 * z)), z


def ring(way, far, r=0.42, a=-50, b=250):
    """Points of a turn about the axis: a part of a circle round the end of the line, seen in space."""
    side = (0, 0, 1) if abs(way[2]) < 0.9 else (1, 0, 0)
    u = (way[1] * side[2] - way[2] * side[1], way[2] * side[0] - way[0] * side[2], way[0] * side[1] - way[1] * side[0])
    n = math.hypot(*u)
    u = tuple(v / n for v in u)
    v = (way[1] * u[2] - way[2] * u[1], way[2] * u[0] - way[0] * u[2], way[0] * u[1] - way[1] * u[0])
    out = []
    for k in range(41):
        t = math.radians(a + (b - a) * k / 40)
        out.append(tuple(far * way[i] + r * (math.cos(t) * u[i] + math.sin(t) * v[i]) for i in range(3)))
    return out


def shape(c, o, axis=None, mirror=False, centre=False):
    held = sorted(SIX, key=lambda p: on(o, p)[1])

    def one(p):
        q, z = on(o, p)
        d = math.dist(o, q)
        c.segment(o, q, color="ink" if z > -0.05 else "muted", width=2.2 if z > -0.05 else 1.5)
        c.circle(q, 0.2 * (1 + 0.12 * z), fill=tint(BALL, 0.6 if z > 0 else 0.78), color=BALL, width=1.1)
        return d

    def line(sign, near):
        way = tuple(sign * v for v in axis)
        along = 1.26 if max(map(abs, axis)) > 0.99 else 0.0
        for lo, hi in ((along, 1.62),):
            a, b = on(o, tuple(lo * v for v in way)), on(o, tuple(hi * v for v in way))
            if (b[1] >= 0) == near:
                c.segment(a[0], b[0], color=AXIS, width=1.7)

    if axis:
        for s in (1, -1):
            line(s, False)
    if mirror:
        one((0, 0, -1))
        c.polygon([on(o, p)[0] for p in ((1.05, 1.05, 0), (-1.05, 1.05, 0), (-1.05, -1.05, 0), (1.05, -1.05, 0))], fill=tint(PLANE, 0.75), color=PLANE, width=1.2)
        held = [p for p in held if p != (0, 0, -1)]
    if mirror:
        held = [p for p in held if p != (0, 0, 1)] + [(0, 0, 1)]
    for p in held:
        if on(o, p)[1] < 0:
            one(p)
    c.circle(o, 0.23, fill="#CBD5E1", color="#475569", width=1.1)
    for p in held:
        if on(o, p)[1] >= 0:
            one(p)
    c.circle(o, 0.23, fill="#CBD5E1", color="#475569", width=1.1)
    if axis:
        for s in (1, -1):
            line(s, True)
        bow = [on(o, p)[0] for p in ring(axis, 1.62)]
        c.path(bow[:-3], color=AXIS, width=1.4)
        c.arrow(bow[-5], bow[-1], color=AXIS, width=1.4)
    if centre:
        c.circle(o, 0.08, fill=AXIS, color="white", width=0.6)
        for p in ((0, 1, 0), (0, 0, 1)):
            a, b = on(o, tuple(1.3 * v for v in p))[0], on(o, tuple(-1.3 * v for v in p))[0]
            for tip in (a, b):
                d = math.dist(o, tip)
                w = ((tip[0] - o[0]) / d, (tip[1] - o[1]) / d)
                c.arrow((tip[0], tip[1]), (tip[0] + 0.32 * w[0], tip[1] + 0.32 * w[1]), color=AXIS, width=1.4)


@figure("i2-00-one-page-of-symmetry", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Five octahedra, each a metal with six equal ligands. First, a line through two opposite ligands with a bent arrow: a quarter turn. Second, a line through the middle of two faces: a third of a turn. "
            "Third, a line through the middle of two edges: half a turn. Fourth, a plane that holds four ligands. Fifth, a dot in the metal and arrows out through opposite ligands: the centre.")
def five(c):
    page(c, FULL, 1.95)
    rows = ((r"$\mathrm{C_4}$", "a quarter turn", {"axis": (0, 0, 1)}), (r"$\mathrm{C_3}$", "a third of a turn", {"axis": (-T, T, T)}), (r"$\mathrm{C_2'}$", "half a turn", {"axis": (0, -H, H)}),
            ("σ", "a mirror", {"mirror": True}), ("i", "the centre", {"centre": True}))
    for k, (sign, says, what) in enumerate(rows):
        x = 1.35 + 2.69 * k
        shape(c, (x, 2.8), **what)
        c.text((x, 0.88), STRUT + sign, gap=0, color=PLANE if sign == "σ" else AXIS)
        c.text((x, 0.4), STRUT + says, gap=0)
