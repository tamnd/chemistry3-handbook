"""M2, Chapter 4: layers with an empty floor between them, and nets with few neighbours. Distances of the records 9009138 and 9011997."""

import itertools
import math

from _m2_04 import *  # noqa: F403
from _m2_04 import FCC, FOUR, FULL, GREY, LARGE, NIGHT, ONE, SMALL, TETRA, THREE, TWO, TYPES, W, WRONG, Solid, company, el, even, np, page, panels, tint, words
from chb.figlib import figure
from chb.figlib import physics as pl

I, CD = el.colour("I"), el.colour("Cd")
COL = {"A": 0.0, "B": 0.5 / 3 ** 0.5, "C": 1 / 3 ** 0.5}
ROW = 3 ** 0.5 / 2
A, H = 424.0, 683.5 / 2                                    # cadmium iodide: steps in the layer, and from one iodide layer to the next, in pm


def iodides(c, x0, y, k, letter, n=3, r=0.5):
    for j in range(n):
        c.circle((x0 + k * A * (COL[letter] + j * ROW), y), k * A * r, fill=tint(I, 0.55), color=I, width=0.7)


@figure("m2-04-sandwich-of-iodide", size=(FULL, 2.75), kind="crystal",
        alt="Left: cadmium iodide from the side. Rows of large iodide balls, small cadmium balls fill the first and the third floor, the second floor is empty. Right: the same crystal as two flat sheets of linked octahedra, one above the other, with a free gap between them.")
def sandwich(c):
    page(c, FULL, 2.75)
    cut = (0.05, 0.05 + 0.52 * W, W - 0.05)
    x = panels(c, cut, 0.1, 6.3, ("from the side", "as linked octahedra"))
    k, y0 = 1.5 / A, 1.4
    x0 = 1.3
    for f, name in enumerate("ABAB"):
        iodides(c, x0, y0 + f * k * H, k, name, r=0.44)
    for f in (0, 2):
        for j in range(3):
            q = (x0 + k * A * (COL["C"] + j * ROW), y0 + (f + 0.5) * k * H)
            c.circle(q, k * 95, fill=CD, color=NIGHT, width=0.7)
    for f, name, col in ((0.5, "full", LARGE), (1.5, "empty", WRONG), (2.5, "full", LARGE)):
        words(c, cut[1] - 0.3, y0 + f * k * H, name, col, pos="left")
    t = TYPES["cdi2"]
    s = Solid(c, (x[1], 3.2), 1.28, 12, 14, cell=t.cell, middle=(1, 1, 0.5))
    for z in (0, 1):
        for i, j in itertools.product(range(3), repeat=2):
            s.body(company(t, np.array([i, j, z], float)), LARGE, opacity=0.7)
    s.paint()


def small_net(c, m, y, k):
    pts = {(i, j) for i in range(5) for j in range(5)}
    at = lambda p: (m + k * (p[0] - 2), y + k * (p[1] - 2))
    for i, j in pts:
        for q in ((i + 1, j), (i, j + 1)):
            if q in pts:
                c.segment(at((i, j)), at(q), color=GREY, width=2.2)
    for p in pts:
        c.circle(at(p), 0.17, fill=tint(ONE, 0.5), color=ONE, width=0.8)


@figure("m2-04-where-it-splits", size=(FULL, 2.7), kind="structure",
        alt="Three drawings of linked balls from the side. Left, layers: strong lines run only to the right and left, and the weak floors between the layers are marked with dashed lines. The crystal splits in one direction. Middle, chains from their end: each chain is a pair of balls with nothing strong to its neighbours, weak lines run in two directions. Right, a net: strong lines in all directions, no weak floor.")
def splits(c):
    page(c, FULL, 2.7)
    x = panels(c, even(3), 0.95, 6.15, ("layers", "chains, from their end", "net"))
    k, y = 0.95, 3.55
    for j in range(5):
        for i in range(4):
            c.segment((x[0] + k * (i - 2), y + k * (j - 2)), (x[0] + k * (i - 1), y + k * (j - 2)), color=GREY, width=2.2)
        for i in range(5):
            c.circle((x[0] + k * (i - 2), y + k * (j - 2)), 0.17, fill=tint(ONE, 0.5), color=ONE, width=0.8)
        if j:
            c.segment((x[0] - 2.15, y + k * (j - 2.5)), (x[0] + 2.15, y + k * (j - 2.5)), color=WRONG, width=1.2, dash="dashed")
    for i, j in itertools.product(range(3), repeat=2):
        q = np.array([x[1] + 1.5 * (i - 1), y + 1.5 * (j - 1)])
        c.segment(q - (0.25, 0.25), q + (0.25, 0.25), color=GREY, width=2.2)
        for u in (-1, 1):
            c.circle(q + (0.25 * u, 0.25 * u), 0.17, fill=tint(ONE, 0.5), color=ONE, width=0.8)
    for u in (-0.75, 0.75):
        c.segment((x[1] + u, y - 2.1), (x[1] + u, y + 2.1), color=WRONG, width=1.2, dash="dashed")
        c.segment((x[1] - 2.1, y + u), (x[1] + 2.1, y + u), color=WRONG, width=1.2, dash="dashed")
    small_net(c, x[2], y, k)
    for m, t in zip(x, ("splits into sheets", "splits into needles", "no weak floor"), strict=True):
        words(c, m, 0.45, t)


@figure("m2-04-guests-between-layers", size=(FULL, 2.95), kind="crystal",
        alt="Three stacks of two sandwiches of large balls. Left: the floor between the sandwiches is empty. Middle: small guests sit in the holes of this floor, and the stack is as high as before. Right: larger guests have pushed the two sandwiches apart, the stack is higher.")
def guests(c):
    page(c, FULL, 2.95)
    x = panels(c, even(3), 0.95, 6.8, ("empty floor", "small guests", "large guests"))
    k = 1.22 / A
    rx = 215.0
    fit = math.sqrt(A * A / 3 + (H / 2) ** 2) - 220
    assert 78 < fit < 79
    for m, g, col in zip(x, (0, 76, 138), (None, TWO, THREE), strict=True):
        more = 0 if g < fit else 2 * (math.sqrt((g + 220) ** 2 - A * A / 3) - H / 2)
        assert g != 138 or 180 < more < 182
        x0, y0 = m - 1.25, 1.75
        z = [0, H, 2 * H + more, 3 * H + more]
        for f, name in enumerate("ABAB"):
            for j in range(3):
                c.circle((x0 + k * A * (COL[name] + j * ROW), y0 + k * z[f]), k * rx * 0.86, fill=tint(I, 0.55), color=I, width=0.7)
        for f in (0, 2):
            for j in range(3):
                c.circle((x0 + k * A * (COL["C"] + j * ROW), y0 + k * (z[f] + H / 2)), k * 80, fill=CD, color=NIGHT, width=0.6)
        if g:
            for j in range(3):
                c.circle((x0 + k * A * (COL["C"] + j * ROW), y0 + k * (z[1] + z[2]) / 2), k * g, fill=col, color=NIGHT, width=0.6)
        words(c, m, 0.45, ("room for a radius of 78 pm", "76 pm: they fit", f"138 pm: {more:.0f} pm thicker")[(g > 0) + (g > 76)])


@figure("m2-04-diamond-half-the-small-holes", size=(FULL, 2.85), kind="crystal",
        alt="Left: a cube with carbon atoms at the corners and in the middle of the faces in grey and four atoms in small holes in orange. Right: the same atoms with lines, each orange atom has lines to four grey atoms. All atoms are carbon.")
def diamond(c):
    page(c, FULL, 2.85)
    x = panels(c, even(2), 0.95, 6.55, ("stack and filled holes", "the bonds"))
    for i, m in enumerate(x):
        s = Solid(c, (m, 3.75), 3.1, 12, 26)
        s.box(width=0.6)
        for p in {tuple((np.array(p) + q) % 1 + np.array(r) * ((np.array(p) + q) % 1 == 0)) for p in FCC for q in [(0, 0, 0)] for r in itertools.product((0, 1), repeat=3)}:
            s.disc(p, "#94A3B8", 0.085)
        for g in FOUR:
            s.disc(g, tint(SMALL, 0.25), 0.085)
            if i:
                near = company(TYPES["diamond"], np.array(g))
                assert len(near) == 4
                for p in near:
                    s.line(g, p, colour=NIGHT, width=1.6)
        s.paint()
    words(c, W / 2, 0.45, "grey and orange: both are carbon, 154 pm apart")


@figure("m2-04-few-neighbours-on-purpose", size=(FULL, 2.7), kind="graph",
        alt="Share of the space that equal touching balls fill, against the number of neighbours. Diamond, 4 neighbours, 34 percent. Simple cube, 6, 52 percent. Body-centred, 8, 68 percent. Close packing, 12, 74 percent.")
def few(c):
    page(c, FULL, 2.7)
    f = pl.Frame(c, (3, 13), (0, 85), box=(1.5, 1.2, W - 0.6, 6.2))
    f.axes(x="", y="", xticks=[4, 6, 8, 12], yticks=[0, 20, 40, 60, 80])
    rows = [(4, math.sqrt(3) * math.pi / 16, "diamond", WRONG, (0.2, -0.05, "right")), (6, math.pi / 6, "simple cube", LARGE, (0.2, -0.15, "right")),
            (8, math.sqrt(3) * math.pi / 8, "body-centred cube", LARGE, (-0.2, 0.2, "left")), (12, math.pi / math.sqrt(18), "close packing", LARGE, (-0.2, 0.25, "left"))]
    c.path([f(n, 100 * v) for n, v, *_ in rows], color=GREY, width=0.8, dash="dashed")
    for n, v, name, col, (dx, dy, pos) in rows:
        q = f(n, 100 * v)
        c.point(q, color=col, r=3.2)
        words(c, q[0] + dx, q[1] + dy, rf"{name}, {100 * v:.0f}\,\%", col, pos=pos)
    words(c, (1.5 + W - 0.6) / 2, 0.35, "neighbours of one ball")
    words(c, 1.0, 6.6, "percent of the space inside touching balls", pos="right")


@figure("m2-04-silica-in-two-dimensions", size=(FULL, 2.9), kind="structure",
        alt="Left: one tetrahedron, a silicon atom with four oxygen atoms. Right: a flat net of triangles, each triangle is a tetrahedron from above, silicon in the middle. The triangles are linked in rings of six, and each corner belongs to two triangles.")
def silica(c):
    page(c, FULL, 2.9)
    cut = (0.05, 0.05 + 0.3 * W, W - 0.05)
    x = panels(c, cut, 0.95, 6.65, ("one tetrahedron", "many of them, seen from above"))
    si, ox = el.colour("Si"), el.colour("O")
    s = Solid(c, (x[0], 3.9), 0.95, 28, 14, middle=(0, 0, 0))
    s.body(TETRA, SMALL, opacity=0.45, back=True)
    s.disc((0, 0, 0), si, 0.2, up=5)
    for p in TETRA:
        s.disc(p, ox, 0.17, up=6)
    s.paint()
    k = 0.6                                                 # half of the distance of two silicon atoms in the net
    mid, up = np.array([x[1], 3.8]), []
    for i, j in itertools.product(range(-3, 4), repeat=2):
        g = np.array([math.sqrt(3) * (i + j / 2), 1.5 * j]) * 2 * k
        up += [(g + np.array([0, 1]) * k, 1), (g + np.array([0, -1]) * k, -1)]
    lo, hi = (cut[1] + 0.35, 1.2), (cut[2] - 0.3, 6.4)
    tri, ends = [], {}
    for g, sgn in up:
        a = [math.pi / 2 * sgn + t * 2 * math.pi / 3 + math.pi for t in range(3)]
        pts = [mid + g + k * np.array([math.cos(t), math.sin(t)]) for t in a]
        if all(lo[0] < p[0] < hi[0] and lo[1] < p[1] < hi[1] for p in pts):
            tri.append((mid + g, pts))
            for p in pts:
                ends.setdefault((round(p[0], 2), round(p[1], 2)), []).append(1)
    for g, pts in tri:
        c.polygon(pts, fill=tint(SMALL, 0.6), color=SMALL, width=0.9)
        c.circle(g, 0.15, fill=si, color=NIGHT, width=0.6)
    assert max(len(v) for v in ends.values()) == 2
    for p in ends:
        c.circle(p, 0.15, fill=ox, color=NIGHT, width=0.6)
    words(c, x[0], 0.45, "4 O for 1 Si")
    words(c, x[1], 0.45, "three corners of each are linked, the fourth looks at you")


_ = I
