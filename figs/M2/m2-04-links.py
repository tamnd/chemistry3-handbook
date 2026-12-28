"""M2, Chapter 4: polyhedra that share corners, edges and faces. Places from the records 1010031, 9004141, 9008213 and 9004137."""

import itertools
import math

from _m2_04 import *  # noqa: F403
from _m2_04 import FULL, GREY, LARGE, NIGHT, ONE, OCTA, SMALL, TETRA, TYPES, W, WRONG, Solid, X, company, el, even, lines, np, page, panels, put, tetra, tint, words
from chb.figlib import figure

RED = el.colour("O")
R3 = math.sqrt(3)


def turned(kind):
    """The corners of an octahedron round the origin that shares a corner, an edge or a face with its mirror picture along x, and the distance of the centres."""
    o = np.array(OCTA, float)
    if kind == 1:
        return o, 2.0
    if kind == 2:
        r = math.sqrt(0.5)
        return o @ np.array([[r, r, 0], [-r, r, 0], [0, 0, 1]]), math.sqrt(2)
    t = [(s / R3, math.sqrt(2 / 3) * math.cos(a + (s < 0) * math.pi), math.sqrt(2 / 3) * math.sin(a + (s < 0) * math.pi))
         for s in (1, -1) for a in (0.0, 2 * math.pi / 3, 4 * math.pi / 3)]
    return np.array(t), 2 / R3


def pair(c, at, k, kind, turn, tilt):
    s = Solid(c, at=at, k=k, turn=turn, tilt=tilt, middle=(0, 0, 0))
    pts, d = turned(kind)
    left, right = pts - (d / 2, 0, 0), pts * (-1, 1, 1) + (d / 2, 0, 0)
    both = [p for p in left if min(np.linalg.norm(p - q) for q in right) < 1e-6]
    assert len(both) == kind, (kind, len(both))
    s.body(left, LARGE, opacity=0.5)
    s.body(right, ONE, opacity=0.5)
    for p in both:
        s.disc(p, RED, 0.12, up=9)
    for i, p in enumerate(both):
        for q in both[i + 1:]:
            s.parts.append((s.deep((p + q) / 2) + 8, 1, ("draw", lambda c, a=s.on(p), b=s.on(q): c.segment(a, b, color=RED, width=2.0))))
    a, b = (np.array([v * d / 2, 0, 0]) for v in (-1, 1))
    for p in (a, b):
        s.disc(p, el.colour("Ti"), 0.13, up=9)
    s.paint()
    return s.on(a), s.on(b), d


@figure("m2-04-corner-edge-face", size=(FULL, 2.8), kind="structure",
        alt="Three pairs of octahedra. Left: they share one corner, and the two metal ions are 2 steps apart. Middle: they share an edge with two corners, 1.41 steps apart. Right: they share a face with three corners, 1.15 steps apart. One step is the distance from the metal ion to a corner.")
def cef(c):
    page(c, FULL, 2.8)
    x = panels(c, even(3), 1.45, 6.45, ("a corner", "an edge", "a face"))
    for m, kind, text in zip(x, (1, 2, 3), ("2.00", "1.41", "1.15"), strict=True):
        a, b, d = pair(c, (m, 4.35), 1.02, kind, 12, 20)
        assert f"{d:.2f}" == text
        y = 2.3
        for q in (a, b):
            c.segment((q[0], y - 0.12), (q[0], q[1] - 0.2), color=GREY, width=0.6, dash="dotted")
        mid = (a[0] + b[0]) / 2
        c.arrow((mid, y), (a[0], y), color=NIGHT, width=0.9)
        c.arrow((mid, y), (b[0], y), color=NIGHT, width=0.9)
        words(c, m, 1.85, text + " steps")
        words(c, m, 0.95, ("1 shared ion", "2 shared ions", "3 shared ions")[kind - 1], RED)
    words(c, W / 2, 0.3, "one step = from the metal ion to a corner")


@figure("m2-04-share-of-each-link", size=(FULL, 1.3), kind="graph",
        alt="One bar of 100 percent in three parts: 63 percent of the linked pairs share a corner, 27 percent an edge and 10 percent a face.")
def share(c):
    page(c, FULL, 1.3)
    x0, x1 = 0.5, W - 0.5
    k, at = (x1 - x0) / 100, x0
    for v, name, col in ((63, "share a corner", LARGE), (27, "share an edge", SMALL), (10, "a face", WRONG)):
        c.polygon([(at, 0.9), (at + v * k, 0.9), (at + v * k, 2.2), (at, 2.2)], fill=tint(col, 0.45), color=col, width=0.8)
        words(c, at + v * k / 2, 1.55, rf"{v}\,\%")
        words(c, at + v * k / 2, 2.6, name, col)
        at += v * k
    assert abs(at - x1) < 1e-9
    words(c, W / 2, 0.35, "linked pairs in about 5000 oxides")


def rutile_net(s, n, floors, opacity=0.62):
    t = TYPES["rutile"]
    for g in [(i, j, k) for i in range(n + 1) for j in range(n + 1) for k in range(floors)]:
        s.body(company(t, np.array(g, float)), LARGE, opacity=opacity)
    for g in [(i + 0.5, j + 0.5, k + 0.5) for i in range(n) for j in range(n) for k in range(floors)]:
        s.body(company(t, np.array(g)), ONE, opacity=opacity)


@figure("m2-04-rutile-chains", size=(FULL, 3.4), kind="structure",
        alt="Left: four octahedra on top of each other, each shares an edge with the next, and the titanium ions are 296 picometres apart. Middle: five such chains side by side in two colours, linked at corners. Right: the same crystal from above, each chain is seen from its end, and each chain touches four chains of the other colour at corners.")
def chains(c):
    page(c, FULL, 3.4)
    cut = (0.05, 0.05 + 0.24 * W, 0.05 + 0.6 * W, W - 0.05)
    x = panels(c, cut, 0.95, 7.85, ("one chain", "the crystal", "from above"))
    t = TYPES["rutile"]
    s = Solid(c, at=(x[0], 4.4), k=2.45, turn=-14, tilt=14, cell=t.cell, middle=(0, 0, 1.5))
    for k in range(4):
        s.body(company(t, np.array([0, 0, k], float)), LARGE, opacity=0.55)
        s.disc((0, 0, k), el.colour("Ti"), 0.06, up=5)
    s.paint()
    a, b = s.on((0, 0, 1)), s.on((0, 0, 2))
    c.segment(a, b, color=NIGHT, width=1.0)
    s = Solid(c, at=(x[1], 4.4), k=1.95, turn=17, tilt=20, cell=t.cell, middle=(0.5, 0.5, 1.2))
    rutile_net(s, 1, 3)
    s.paint()
    s = Solid(c, at=(x[2], 4.4), k=1.72, turn=0, tilt=90, cell=t.cell, middle=(1, 1, 0))
    rutile_net(s, 2, 1, opacity=0.8)
    s.paint()
    words(c, x[0], 0.45, r"296 pm from Ti to Ti")
    words(c, (x[1] + x[2]) / 2, 0.45, "two colours, one kind of chain: the second is half a cell higher")


PBCA = [((1, 1, 1), (0, 0, 0)), ((-1, -1, 1), (0.5, 0, 0.5)), ((-1, 1, -1), (0, 0.5, 0.5)), ((1, -1, -1), (0.5, 0.5, 0))]


def pbca(p):
    out = []
    for s, t in PBCA:
        q = np.array(p) * s + t
        out += [q % 1, (-q) % 1]
    return out


TITANIA = {
    "rutile": ((459.3, 459.3, 295.9), [(0, 0, 0), (0.5, 0.5, 0.5)], [(X, X, 0), (1 - X, 1 - X, 0), (0.5 + X, 0.5 - X, 0.5), (0.5 - X, 0.5 + X, 0.5)]),
    "brookite": ((917.4, 544.9, 513.8), pbca((0.1289, 0.0972, 0.8628)), pbca((0.0095, 0.1491, 0.1835)) + pbca((0.2314, 0.1110, 0.5366))),
    "anatase": ((378.42, 378.42, 951.46), [(0, 0, 0), (0.5, 0.5, 0.5), (0, 0.5, 0.25), (0.5, 0, 0.75)],
                [((a + 0) % 1, b, (z + u) % 1) for a, b, z in [(0, 0, 0), (0.5, 0.5, 0.5), (0, 0.5, 0.25), (0.5, 0, 0.75)] for u in (0.2081, -0.2081)]),
}


def group(name):
    """The octahedron of one titanium ion and those that share an edge with it, in pm, with the shared edges."""
    edge, ti, ox = TITANIA[name]
    edge = np.array(edge)
    every_o = [(np.array(p) + s) * edge for p in ox for s in itertools.product((-2, -1, 0, 1, 2), repeat=3)]
    every_ti = [(np.array(p) + s) * edge for p in ti for s in itertools.product((-1, 0, 1), repeat=3)]

    def round_it(g):
        near = sorted(every_o, key=lambda q: np.linalg.norm(q - g))[:7]
        assert np.linalg.norm(near[5] - g) < 212 < np.linalg.norm(near[6] - g), (name, [np.linalg.norm(q - g) for q in near])
        return near[:6]
    mid = np.array(ti[0]) * edge
    own, out = round_it(mid), []
    for g in every_ti:
        if 1 < np.linalg.norm(g - mid) < 320:
            other = round_it(g)
            both = [p for p in own if min(np.linalg.norm(p - q) for q in other) < 1e-3]
            if len(both) == 2:
                out.append((g, other, both))
    return mid, own, out


@figure("m2-04-three-titanias", size=(FULL, 2.95), kind="structure",
        alt="One octahedron of titanium dioxide in blue with all octahedra that share an edge with it, and the shared edges in red. In rutile two neighbours, above and below, in a straight chain. In brookite three. In anatase four.")
def titanias(c):
    page(c, FULL, 2.95)
    x = panels(c, even(3), 1.4, 6.8, ("rutile", "brookite", "anatase"))
    looks = {"rutile": (-14, 14), "brookite": (15, 20), "anatase": (24, 12)}
    for m, name, n in zip(x, ("rutile", "brookite", "anatase"), (2, 3, 4), strict=True):
        mid, own, others = group(name)
        assert len(others) == n, (name, len(others))
        s = Solid(c, at=(m, 4.1), k=1 / 205, turn=looks[name][0], tilt=looks[name][1], middle=tuple(mid) if name != "brookite" else tuple(mid))
        s.body(own, ONE, opacity=0.75, up=30)
        for g, pts, both in others:
            s.body(pts, LARGE, opacity=0.45)
            p, q = both
            s.parts.append((s.deep((p + q) / 2) + 900, 1, ("draw", lambda c, a=s.on(p), b=s.on(q): c.segment(a, b, color=RED, width=2.4))))
        s.paint()
        words(c, m, 0.95, f"{n} edges shared")
    words(c, W / 2, 0.35, r"formula of each: TiO$_2$", GREY)


@figure("m2-04-count-the-shares", size=(FULL, 2.7), kind="structure",
        alt="Three octahedra with a number at each corner, the number of octahedra that own this corner. Rhenium trioxide: 2 at each corner, so 6 times one half is 3 oxygen ions. Rutile: 3 at each corner, 6 thirds are 2. Rock salt: 6 at each corner, 6 sixths are 1.")
def count(c):
    page(c, FULL, 2.7)
    x = panels(c, even(3), 1.6, 6.2, ("ReO$_3$", "TiO$_2$, rutile", "NaCl"))
    for m, n, text in zip(x, (2, 3, 6), (r"$6 \times \frac12 = 3$", r"$6 \times \frac13 = 2$", r"$6 \times \frac16 = 1$"), strict=True):
        s = Solid(c, at=(m, 3.9), k=1.5, turn=20, tilt=18, middle=(0, 0, 0))
        s.body(OCTA, LARGE, opacity=0.45, back=True)
        s.disc((0, 0, 0), el.colour("Ti"), 0.13, up=5)
        for p in OCTA:
            s.disc(p, "#FFFFFF", 0.17, str(n), edge=RED, up=6)
        s.paint()
        words(c, m, 1.05, text)
    words(c, W / 2, 0.35, "in a circle: how many octahedra share this corner", GREY)


@figure("m2-04-check-what-formula", size=(FULL, 2.5), kind="structure",
        alt="Two flat nets of squares with a metal ion M in the middle of each square and an ion X at each corner. Net 1: squares that touch only at corners, like the black fields of a chess board, each corner belongs to two squares. Net 2: squares side by side without gaps, each corner belongs to four squares.")
def what_formula(c):
    page(c, FULL, 2.5)
    x = panels(c, even(2), 0.75, 5.7, ("net 1", "net 2"))
    k = 0.92
    for i, m in enumerate(x):
        at = np.array([m - 2 * k, 3.22 - 2 * k])
        squares = [(a, b) for a in range(4) for b in range(4) if i == 1 or (a + b) % 2 == 0]
        for a, b in squares:
            q = [at + k * np.array(p) for p in ((a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1))]
            c.polygon(q, fill=tint(LARGE, 0.55), color=LARGE, width=0.9)
            c.circle(at + k * np.array((a + 0.5, b + 0.5)), 0.12, fill=el.colour("Ti"), color=NIGHT, width=0.6)
        for p in {(a + u, b + v) for a, b in squares for u in (0, 1) for v in (0, 1)}:
            c.circle(at + k * np.array(p), 0.15, fill=RED, color=NIGHT, width=0.6)
    for dx, col, name in ((-2.2, el.colour("Ti"), "M"), (0.9, RED, "X")):
        c.circle((W / 2 + dx, 0.32), 0.13, fill=col, color=NIGHT, width=0.6)
        words(c, W / 2 + dx + 0.3, 0.32, name, pos="right")


_ = (TETRA, put, tetra, lines)
