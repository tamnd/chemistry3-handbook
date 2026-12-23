"""P3, Chapter 4, fig:one-round-trip-in-squares. A round on a net of isotherms and adiabats. The plane is a made-up substance: the map from
(S, T) to (V, p) keeps areas, as it must for every substance."""

import math

from _p3_04 import BACK, BIG, COLD, ENTROPY, FILL, GREY, HEAT, STOCK, WORK, page, say, tint

from chb.figlib import FULL, figure

H = 3.1


def place(s, t):
    """The place in cm of the entropy s and the temperature t, both counted in meshes."""
    v, p = 0.78 * s - 0.3 * t, 0.62 * t - 0.2 * s
    p += 0.045 * (v - 3.2) ** 2
    return 2.8 + v, 1.95 + p


def corner(s, t, h=1e-4):
    a, b, q = place(s + h, t), place(s, t + h), place(s, t)
    return ((a[0] - q[0]) * (b[1] - q[1]) - (a[1] - q[1]) * (b[0] - q[0])) / h ** 2


assert max(abs(corner(s, t) - corner(1, 1)) for s in range(8) for t in range(7)) < 1e-3   # areas are kept

M = 0.5                                                              # the side of a mesh of the net
INSIDE = {(i, j) for i in range(15) for j in range(15) if ((M * i + M / 2 - 3.5) / 3.12) ** 2 + ((M * j + M / 2 - 3.5) / 3.0) ** 2 < 1}


def edge():
    """The sides of the meshes that have a mesh on one side only, clockwise in the plane of S and T."""
    out = []
    for i, j in INSIDE:
        for (a, b), there in ((((i, j + 1), (i + 1, j + 1)), (i, j + 1)), (((i + 1, j + 1), (i + 1, j)), (i + 1, j)), (((i + 1, j), (i, j)), (i, j - 1)),
                              (((i, j), (i, j + 1)), (i - 1, j))):
            if there not in INSIDE:
                out.append((a, b))
    return out


EDGE = edge()
assert sum(b[0] - a[0] for a, b in EDGE) == 0 and sum(b[1] - a[1] for a, b in EDGE) == 0
assert all(sum(b == p for _, b in EDGE) == 1 for p, _ in EDGE)              # one closed way


def mesh(p, q, n=4):
    return line((M * p[0], M * p[1]), (M * q[0], M * q[1]), n)


def line(p, q, n=16):
    return [place(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n) for k in range(n + 1)]


def turning(c, pts, colour):
    """Four arrows inside a mesh, clockwise."""
    m = (sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4)
    q = [(m[0] + 0.72 * (p[0] - m[0]), m[1] + 0.72 * (p[1] - m[1])) for p in pts]
    for k in range(4):
        a, b = q[k], q[(k + 1) % 4]
        c.arrow((a[0] + 0.08 * (b[0] - a[0]), a[1] + 0.08 * (b[1] - a[1])), (b[0] - 0.08 * (b[0] - a[0]), b[1] - 0.08 * (b[1] - a[1])), color=colour, width=1.1)


@figure("p3-04-round-trip-in-squares", size=(FULL, H), kind="graph",
        alt="Left: the plane of pressure and volume with a net of slanted lines, isotherms and steeper adiabats. A smooth closed curve lies on it, and the meshes inside form a "
            "patch with an edge of small stairs. Right: two neighbour meshes, large, with arrows that run round in both. On the line between them the arrows are "
            "opposite.")
def net(c):
    page(c, FULL, H)
    c.arrow((0.35, 0.4), (8.9, 0.4), width=0.8)
    c.arrow((0.35, 0.4), (0.35, 7.4), width=0.8)
    c.label((8.9, 0.4), "V", pos="below left")
    c.label((0.35, 7.4), "p", pos="right")
    for k in range(15):
        c.path(line((-0.15, M * k), (7.15, M * k)), color=tint(HEAT, 0.4), width=0.45, layer=BACK)
    for k in range(15):
        c.path(line((M * k, -0.15), (M * k, 7.15)), color=tint(GREY, 0.35), width=0.45, layer=BACK)
    for i, j in INSIDE:
        c.path([*mesh((i, j), (i + 1, j)), *mesh((i + 1, j), (i + 1, j + 1)), *mesh((i + 1, j + 1), (i, j + 1)), *mesh((i, j + 1), (i, j))], closed=True, color=None,
               fill=tint(WORK, 0.86), layer=FILL)
    for a, b in EDGE:
        c.path(mesh(a, b), color=WORK, width=1.1)
    c.path([place(3.5 + 3.12 * math.cos(math.radians(a)), 3.5 + 3.0 * math.sin(math.radians(a))) for a in range(361)], color=ENTROPY, width=1.6)
    a, b = (place(3.5 + 3.12 * math.cos(math.radians(x)), 3.5 + 3.0 * math.sin(math.radians(x))) for x in (50, 47))
    c.arrow(a, (a[0] + 6 * (b[0] - a[0]) / 3, a[1] + 6 * (b[1] - a[1]) / 3), color=ENTROPY, width=1.8)
    say(c, *place(7.2, 7.0), "isotherms", HEAT, "right", gap=3)
    x, y, w, h = 9.75, 2.7, 1.8, 1.7
    skew = lambda u, v: (x + u * w - 0.25 * v, y + v * h - 0.22 * u)
    for i, col in ((0, HEAT), (1, COLD)):
        m = [skew(i, 0), skew(i, 1), skew(i + 1, 1), skew(i + 1, 0)]
        c.polygon(m, color=STOCK, fill=tint(WORK, 0.9), width=0.9)
        turning(c, m, col)
    c.segment(skew(1, 0), skew(1, 1), color=STOCK, width=2.0)
    say(c, x + w - 0.1, 1.75, "on this line they cancel")
    c.segment((x + w, 1.95), (skew(1, 0)[0], skew(1, 0)[1] - 0.05), color=GREY, width=0.6)
    say(c, x + w - 0.1, 5.0, "two neighbours")
    assert skew(2, 0)[0] < BIG
