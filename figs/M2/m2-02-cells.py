"""M2, Chapter 2: boxes in space. The seven systems, the cube that is not cubic, screws, rutile and quartz."""

import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_02 import (
    AXIS,
    FIRST,
    LIGHT,
    SECOND,
    Cell,
    Space,
    atoms,
    body,
    copies,
    moves,
    page,
    sign,
    words,
)
from chb.figlib import FULL, figure, tint


@figure("m2-02-seven-boxes", size=(FULL, 3.3), kind="crystal",
        alt="Seven boxes. Triclinic, slanted, without an axis. Monoclinic with one axis of order 2. Orthorhombic with three. Tetragonal with one "
            "of order 4. Trigonal with one of order 3. Hexagonal with one of order 6. Cubic with four axes of order 3 along the diagonals.")
def seven(c):
    page(c, FULL, 3.3)
    kinds = [
        ("triclinic", Cell(430, 350, 500, 80, 72, 68), []),
        ("monoclinic", Cell(450, 480, 340, beta=112, up="b"), [((0.5, 0, 0.5), (0.5, 1, 0.5), 2)]),
        ("orthorhombic", Cell(330, 440, 520), [((0.5, 0.5, 0), (0.5, 0.5, 1), 2), ((0, 0.5, 0.5), (1, 0.5, 0.5), 2), ((0.5, 0, 0.5), (0.5, 1, 0.5), 2)]),
        ("tetragonal", Cell(370, 370, 520), [((0.5, 0.5, 0), (0.5, 0.5, 1), 4)]),
        ("trigonal", Cell(400, 400, 480, gamma=120), [((0, 0, 0), (0, 0, 1), 3)]),
        ("hexagonal", Cell(400, 400, 480, gamma=120), [((0, 0, 0), (0, 0, 1), 6)]),
        ("cubic", Cell(420), [((0, 0, 0), (1, 1, 1), 3), ((1, 0, 0), (0, 1, 1), 3), ((0, 1, 0), (1, 0, 1), 3), ((1, 1, 0), (0, 0, 1), 3)]),
    ]
    for k, (name, cell, axes) in enumerate(kinds):
        x, y = (1.75 + 3.32 * k, 6.35) if k < 4 else (3.4 + 3.32 * (k - 4), 2.25)
        s = Space(cell, 0.00385, (x, y), 18.0 if name in ("trigonal", "hexagonal") else -28.0, 16.0)
        s.frame(width=1.0)
        ends = []
        for p, q, order in axes:
            p, q = np.array(p, float), np.array(q, float)
            more = 0.16 if order != 3 or name == "trigonal" else 0.12
            a, b = p - more * (q - p), q + more * (q - p)
            s.line(a, b, AXIS, 1.0)
            ends.append((s.xy(b), order))
        s.draw(c)
        for e, order in ends:
            sign(c, e, order, 0.13)
        words(c, x, y - 1.72, name)


BODY = [((0.0, 0.0, 0.0), "C", 0.17), ((125.0, 20.0, 25.0), "N", 0.15), ((-95.0, -65.0, -30.0), "O", 0.15), ((-15.0, 40.0, 140.0), "S", 0.2)]


@figure("m2-02-cube-with-no-cube", size=(FULL, 2.6), kind="crystal",
        alt="Two cubes of the same size. The left one has the same ball at each corner. In the right one the same small molecule of four different "
            "balls sits at each corner, always turned the same way, and it has no symmetry.")
def cube(c):
    page(c, FULL, 2.6)
    for x, name, two in ((3.4, "cubic", False), (10.0, "triclinic", True)):
        s = Space(Cell(500), 0.0059, (x, 3.55), -24.0, 15.0)
        s.frame(width=0.9)
        for p in itertools.product((0, 1), repeat=3):
            if two:
                q = s.go(p)
                for d, e, r in BODY:
                    s.ball(q + np.array(d) * 0.72, e, r, space=True)
                    if any(d):
                        s.stick(q, q + np.array(d) * 0.72, "#9CA3AF", 2.0, space=True)
            else:
                s.ball(p, "Cu", 0.26)
        s.draw(c)
        words(c, x, 0.85, name)
        words(c, x, 0.38, "ideal", colour="mutedtext")


@figure("m2-02-screw-of-two", size=(FULL, 3.3), kind="crystal",
        alt="An upright axis three times. First one body and its place after half a turn, drawn light. Then the push up by half of the edge b. Then "
            "the whole stair: bodies in turn on the right and on the left, with the edge b between two bodies on the same side.")
def two(c):
    page(c, FULL, 3.3)
    edge, out = 520.0, np.array([175.0, 40.0, 0.0])
    for k, name in enumerate(("half a turn", "and half an edge up", "again and again")):
        x = 2.2 + 4.5 * k
        s = Space(Cell(400, 400, edge), 0.0066, (x, 1.65), -20.0, 12.0, centre=(0, 0, 0))
        s.line((0, 0, -0.1), (0, 0, 1.62), AXIS, 1.4, n=30)
        def spot(n):
            return (1 if n % 2 == 0 else -1) * out + np.array([0, 0, edge * n / 2])
        def show(n, light, at=None, s=s, spot=spot):
            way = (1 if n % 2 == 0 else -1) * np.array([0.35, -0.5, 0.8]) * np.array([1, 1, 0]) + np.array([0, 0, 0.55])
            q = spot(n) if at is None else at
            body(s, q, way, tint(FIRST, light), tint(SECOND, light), 0.27, 135.0)
        if k == 0:
            show(0, 0)
            show(1, 0.72, spot(1) - np.array([0, 0, edge / 2]))
        elif k == 1:
            show(0, 0)
            show(1, 0.72, spot(1) - np.array([0, 0, edge / 2]))
            show(1, 0)
        else:
            for n in range(4):
                show(n, 0)
        s.draw(c)
        sign(c, tuple(s.on((0, 0, 1.68 * edge))), 2, 0.16)
        if k == 0:
            t = np.radians(np.linspace(200, 338, 30))
            c.path([tuple(s.on((210 * math.cos(w), 210 * math.sin(w), -70))) for w in t][::-1], color=AXIS, width=1.3, arrow="->")
        if k == 1:
            a, b = s.on(spot(1) - np.array([275 - 175, 0, edge / 2])), s.on(spot(1) - np.array([275 - 175, 0, 0]))
            c.path([tuple(a), tuple(b)], color=AXIS, width=1.3, arrow="->")
            c.label((a[0] - 0.12, (a[1] + b[1]) / 2), "b/2", pos="left", color=AXIS, gap=0)
        if k == 2:
            a, b = s.on(spot(0) + np.array([175, 0, 0])), s.on(spot(2) + np.array([175, 0, 0]))
            c.path([tuple(a), tuple(b)], color="ink", width=1.1, arrow="<->")
            c.label((a[0] + 0.15, (a[1] + b[1]) / 2), "b", pos="right", gap=0)
        words(c, x, 0.3, name)


@figure("m2-02-screws-of-three", size=(FULL, 3.2), kind="crystal",
        alt="Two upright axes with balls round them. At the left, 3 1, the shortest way from ball to ball climbs to the right in front of the axis. "
            "At the right, 3 2, it climbs to the left.")
def three(c):
    page(c, FULL, 3.2)
    edge, r = 480.0, 185.0
    for x, m, name in ((3.4, 1, "a right stair"), (10.1, 2, "a left stair")):
        s = Space(Cell(400, 400, edge), 0.0056, (x, 1.35), 0.0, 14.0, centre=(0, 0, 0))
        s.line((0, 0, -0.08), (0, 0, 2.06), AXIS, 1.4, n=60)
        turn = 1 if m == 1 else -1
        def at(n, turn=turn):
            w = math.radians(-90 - 12 * turn + 120 * turn * n)
            return np.array([r * math.cos(w), r * math.sin(w), edge * n / 3])
        for n in range(6):
            way = [np.array([r * math.cos(w), r * math.sin(w), h]) for w, h in zip(np.radians(np.linspace(0, 120 * turn, 13) + 120 * turn * n - 90 - 12 * turn), np.linspace(edge * n / 3, edge * (n + 1) / 3, 13), strict=True)]
            for p, q in itertools.pairwise(way):
                s.stick(p, q, tint(FIRST, 0.55), 1.8, space=True, edge=False)
        for n in range(7):
            s.ball(at(n), FIRST if n % 3 == 0 else SECOND, 0.23, space=True)
        s.draw(c)
        sign(c, tuple(s.on((0, 0, 2.14 * edge))), 3, 0.18)
        c.label((x + 0.45, s.on((0, 0, 2.14 * edge))[1]), f"3_{m}", pos="center", color=AXIS)
        a, b = s.on((290, 0, at(0)[2])) , s.on((290, 0, at(3)[2]))
        low = s.on(at(0))[1] - a[1]
        c.path([(a[0], a[1] + low), (b[0], b[1] + low)], color="ink", width=1.0, arrow="<->")
        c.label((a[0] + 0.15, (a[1] + b[1]) / 2 + low), "c", pos="right", gap=0)
        words(c, x, 0.35, name)


RUTILE = 9004141


@figure("m2-02-rutile-from-two-lines", size=(FULL, 2.5), kind="crystal",
        alt="Rutile. Left the cell with the two atoms of the list, one titanium and one oxygen. In the middle the full cell with titanium at the "
            "corners and in the centre and four oxygen atoms inside or on the floor and the lid. Right the cell from above with six bonds from the centre titanium.")
def rutile(c):
    page(c, FULL, 2.5)
    cell, given = Cell.of(RUTILE), atoms(RUTILE)
    assert [a[1] for a in given] == ["Ti", "O"]
    full = []
    for _, e, p in given:
        for q in copies(RUTILE, p):
            for d in itertools.product((0, 1), repeat=3):
                if all(v < 1.0001 for v in q + np.array(d)):
                    full.append((e, q + np.array(d)))
    assert sum(e == "Ti" for e, _ in full) == 9 and sum(e == "O" for e, _ in full) == 6
    for k, (x, name) in enumerate(((2.2, "the list"), (6.7, "all copies"), (11.2, "from above"))):
        s = Space(cell, 0.0061, (x, 3.7), -24.0 if k < 2 else 0.0, 16.0 if k < 2 else 90.0)
        s.frame(width=0.9)
        for e, p in ([(a[1], a[2]) for a in given] if k == 0 else full):
            s.ball(p, e, 0.17 if e == "O" else 0.23)
        if k == 2:
            near = [(p, float(np.linalg.norm(cell.M @ (p - 0.5)))) for e, p in full if e == "O"]
            joined = [p for p, d in near if d < 210]
            assert len(joined) == 6, near
            for p in joined:
                s.stick((0.5, 0.5, 0.5), p, LIGHT, 2.4)
        s.draw(c)
        if k == 0:
            s.names(c, "abc")
        words(c, x, 0.5, name)


QUARTZ = 1526860


def quartz():
    """The tetrahedra along the screw axis: (silicon, four oxygens) in pm, with the axis along the third direction through the origin."""
    cell = Cell.of(QUARTZ)
    M = cell.M
    si = next(p for _, e, p in atoms(QUARTZ) if e == "Si")
    ox = next(p for _, e, p in atoms(QUARTZ) if e == "O")
    allsi, allox = copies(QUARTZ, si), copies(QUARTZ, ox)
    assert len(allsi) == 3 and len(allox) == 6
    cloud = [M @ (p + np.array(d)) for p in allox for d in itertools.product(range(-3, 4), range(-3, 4), range(-2, 4))]
    turn = [(W, w) for W, w in moves(QUARTZ) if abs(np.linalg.det(W) - 1) < 1e-9 and round(np.trace(W)) == 0 and abs(w[2] - 1 / 3) < 1e-3]
    best = None
    for W, w in turn:
        for d in itertools.product((-1, 0, 1), repeat=2):
            v = w[:2] + np.array(d)
            o = np.linalg.solve(np.eye(2) - W[:2, :2], v)
            for p in allsi:
                for e in itertools.product((-1, 0, 1), repeat=2):
                    q = p + np.array([*e, 0])
                    r = np.linalg.norm(M @ np.array([q[0] - o[0], q[1] - o[1], 0]))
                    if r > 60 and (best is None or r < best[0] - 1e-6):
                        best = (r, W, w + np.array([*d, 0]), o, q)
    r, W, w, o, q = best
    chain = []
    for n in range(4):
        S = M @ q
        four = sorted(cloud, key=lambda t, S=S: np.linalg.norm(t - S))[:4]
        assert 155 < np.linalg.norm(four[0] - S) and np.linalg.norm(four[3] - S) < 170
        chain.append((S, four))
        q = W @ q + w
    zero = M @ np.array([o[0], o[1], 0])
    return r, [(S - zero, [t - zero for t in four]) for S, four in chain]


@figure("m2-02-quartz-left-and-right", size=(FULL, 3.5), kind="crystal",
        alt="Two chains of tetrahedra that share corners and climb round an upright axis. Left the chain climbs to the right, with the sign 3 1. "
            "Right is its mirror image, with the sign 3 2. Between them stands a dashed mirror.")
def chains(c):
    page(c, FULL, 3.5)
    r, chain = quartz()
    mean = float(np.mean([S[2] for S, _ in chain]))
    for x, flip, name, m in ((3.4, 1, r"P3_1 21", 1), (10.1, -1, r"P3_2 21", 2)):
        s = Space(Cell(500), 0.0072, (x, 4.7), 0.0, 9.0, centre=(0, 0, 0))
        def on(p, flip=flip):
            w = math.radians(35)
            q = np.array([math.cos(w) * p[0] - math.sin(w) * p[1], math.sin(w) * p[0] + math.cos(w) * p[1], p[2] - mean])
            return q * np.array([flip, 1, 1])
        for S, four in chain:
            corner = [on(t) for t in four]
            for tri in itertools.combinations(corner, 3):
                s.face(tri, tint(FIRST, 0.62), "#0B4F4F", 0.7, space=True, opacity=0.55)
            for t in corner:
                s.ball(t, "O", 0.13, space=True)
            s.ball(on(S), SECOND, 0.12, space=True)
        s.line((0, 0, -0.93), (0, 0, 0.93), AXIS, 1.3, n=40)
        s.draw(c)
        top = tuple(s.on((0, 0, 1.0 * 500)))
        sign(c, top, 3, 0.16)
        c.label((top[0] + 0.45, top[1]), f"3_{m}", pos="center", color=AXIS)
        c.label((x, 0.45), name, pos="center")
    c.segment((6.75, 1.2), (6.75, 8.3), color="#1D4ED8", width=1.2, dash="dashed")
    words(c, 6.75, 0.85, "mirror", colour="#1D4ED8")
    assert 100 < r < 200

