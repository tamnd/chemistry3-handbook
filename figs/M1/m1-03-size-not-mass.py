"""M1, Chapter 3, fig:avg-size-not-mass. Two chains with 24 units each, one straight and one with branches."""

from _m1 import walk

from _m1_03 import FULL, GREY, INK, MASS, NUM, SOFT, bold, figure, math, page, say, tint

UNITS = 24


def beads(c, pts, ink, bonds):
    for a, b in bonds:
        c.segment(pts[a], pts[b], color=ink, width=1.2)
    for p in pts:
        c.circle(p, 0.12, n=16, color=ink, fill=tint(ink, 0.5), width=0.8)


def around(pts):
    x, y = (sum(p[k] for p in pts) / len(pts) for k in (0, 1))
    return x, y, max(math.dist(p, (x, y)) for p in pts) + 0.2


def bush(x, y, step=0.27):
    """A backbone of 8 beads and 8 branches of two beads, up and down in turn."""
    pts, bonds = [], []
    for k in range(8):
        pts.append((x + step * k, y + (0.07 if k % 2 else -0.07)))
        if k:
            bonds.append((k - 1, k))
    for k in range(8):
        s = 1 if k % 2 else -1
        a, b = pts[k]
        n = len(pts)
        pts += [(a + 0.02 * s, b + s * step), (a + 0.06 * s, b + 2 * s * step)]
        bonds += [(k, n), (n, n + 1)]
    return pts, bonds


@figure("m1-03-size-not-mass", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Left: a chain of 24 beads that wanders and fills a wide dashed circle. Middle: 24 beads as a bush with a short backbone and eight branches, in a circle of about two thirds of the width. Right: a graph of what leaves the column, first the straight chain and "
            "later the bush.")
def shapes(c):
    page(c, FULL, 2.5)
    line = walk(UNITS, (0, 0), 0.27, 55, 1695)
    x, y, r = around(line)
    line = [(a - x + 2.35, b - y + 3.4) for a, b in line]
    pts, bonds = bush(0, 0)
    assert len(pts) == UNITS
    u, v, q = around(pts)
    pts = [(a - u + 6.5, b - v + 3.4) for a, b in pts]
    for (cx, s, ink) in ((2.35, r, MASS), (6.5, q, NUM)):
        c.circle((cx, 3.4), s, n=80, color=ink, fill=tint(ink, 0.94), width=1.0, dash="dashed")
    beads(c, line, MASS, [(k, k + 1) for k in range(UNITS - 1)])
    beads(c, pts, NUM, bonds)
    say(c, 2.35, 0.55, bold("straight: 24 units"), color=MASS)
    say(c, 6.5, 0.55, bold("branched: 24 units"), color=NUM)
    x0, x1, y0 = 8.9, 13.2, 1.55
    for at, ink in ((10.2, MASS), (11.75, NUM)):
        hill = [(x0 + (x1 - x0) * k / 120, y0 + 2.5 * math.exp(-((x0 + (x1 - x0) * k / 120 - at) / 0.34) ** 2 / 2)) for k in range(121)]
        c.polygon([(x0, y0), *hill, (x1, y0)], fill=tint(ink, 0.75), color=None, width=0)
        c.path(hill, color=ink, width=1.6)
    c.arrow((x0, y0), (x1 + 0.1, y0), color=INK, width=1.0)
    say(c, 10.2, 4.45, "first", color=MASS)
    say(c, 11.85, 4.45, "later", color=NUM)
    say(c, x1, 1.15, "liquid that has left", pos="left", color=GREY)
    c.segment((8.45, 0.4), (8.45, 5.9), color=SOFT, width=0.8)
