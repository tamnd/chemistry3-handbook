"""Shared by the figures of F7, Chapter 13: the 17 plane groups from data/F7/patterns, plane lattices, the tiling of Penrose, the row of
long and short pieces, and the points that an ordered thing throws on a screen. Every pattern is made by the moves of its group, and no
copy is placed by hand.

    wall(c, "p4gm", (0, 0, 4, 4), 1.6)          # the motif in all places of the group, inside the box
    signs(c, "p4gm", (0, 0, 4, 4), 1.6)         # its mirror lines, its glide lines and the centres of its turns
    rhombs, corners = penrose(5)                # the two shapes with edges of the length 1, and the corners of the tiling
"""

import csv
import functools
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
from _f7 import INVERSION, MIRROR, RIGHT, SAME, TURN, WRONG, mark, page, tint  # noqa: F401

from chb.figlib import geom

GLIDE, STEP, TILE_A, TILE_B = "#0D9488", "#BE123C", "#F3D9A4", "#B9CCE8"          # a glide line, a step of the lattice, and two tiles
DATA = Path(__file__).resolve().parents[2] / "data" / "F7"
GOLD = (1 + math.sqrt(5)) / 2


def read(folder, name):
    with open(DATA / folder / "extract" / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


GROUPS = {r["name"]: r for r in read("patterns", "groups")}
MOVES = {g: [(*[int(r[k]) for k in "abcd"], Fraction(r["u"]), Fraction(r["v"])) for r in read("patterns", "moves") if r["name"] == g] for g in GROUPS}
CELL = {"oblique": ((1.0, 0.0), (0.32, 0.88)), "rectangular": ((1.0, 0.0), (0.0, 1.36)), "centred": ((1.0, 0.0), (0.0, 1.5)),
        "square": ((1.0, 0.0), (0.0, 1.0)), "hexagonal": ((1.0, 0.0), (-0.5, math.sqrt(3) / 2))}
FLAG = [(0.0, 0.0), (1.0, 0.0), (0.0, 0.52)]                                     # the motif: a flag, with no move of its own


def cell(name, a=1.0):
    """The two steps of the cell in centimetres, as the columns of a matrix."""
    return a * np.array(CELL[GROUPS[name]["lattice"]]).T


def hand(m):
    """+1 for a turn and -1 for a move with a mirror."""
    return m[0] * m[3] - m[1] * m[2]


def do(m, p):
    return np.array([m[0] * p[0] + m[1] * p[1] + float(m[4]), m[2] * p[0] + m[3] * p[1] + float(m[5])])


def around_box(B, box, far=1):
    """All steps of the lattice that can reach the box."""
    x0, y0, x1, y1 = box
    back = np.linalg.inv(B)
    c = np.array([back @ np.array(p) for p in ((x0, y0), (x0, y1), (x1, y0), (x1, y1))])
    lo, hi = np.floor(c.min(0)).astype(int) - far, np.ceil(c.max(0)).astype(int) + far
    return [(i, j) for i in range(lo[0], hi[0] + 1) for j in range(lo[1], hi[1] + 1)]


def inside(pts, box, slack=1e-9):
    return all(box[0] - slack <= x <= box[2] + slack and box[1] - slack <= y <= box[3] + slack for x, y in pts)


def copies(name, box, a, shape=None, at=(0.12, 0.1), size=0.3, turn=0.0, origin=(0.0, 0.0), keep=inside):
    """All copies of a shape in the box, each as (points in centimetres, +1 or -1). The first copy sits at `at`, in parts of the cell, and has
    the size `size`, in parts of the first step. origin is the place of the corner of a cell on the page."""
    B, out, o = cell(name, a), [], np.array(origin)
    w = math.radians(turn)
    first = [np.linalg.solve(B, a * size * np.array([x * math.cos(w) - y * math.sin(w), x * math.sin(w) + y * math.cos(w)])) + np.array(at) for x, y in shape or FLAG]
    for n in around_box(B, (box[0] - o[0], box[1] - o[1], box[2] - o[0], box[3] - o[1])):
        for m in MOVES[name]:
            pts = [tuple(o + B @ (do(m, p) + np.array(n))) for p in first]
            if keep(pts, box):
                out.append((pts, hand(m)))
    return out


def wall(c, name, box, a, both=(TURN, MIRROR), width=0.6, **kw):
    """The pattern of a group: blue copies come by turns and steps, orange ones by a mirror or a glide."""
    for pts, h in copies(name, box, a, **kw):
        c.path(pts, closed=True, color=both[h < 0], fill=tint(both[h < 0], 0.45), width=width)


@functools.lru_cache(maxsize=None)
def elements(name):
    """The lines and centres in one cell: mirrors and glides as (kind, direction, point), centres as (order, point), all in parts of the cell."""
    steps = {m[4:] for m in MOVES[name] if m[:4] == (1, 0, 0, 1)}
    lines, centres = {}, {}
    for m in MOVES[name]:
        for i in range(-3, 4):
            for j in range(-3, 4):
                a, b, c, d, u, v = *m[:4], m[4] + i, m[5] + j
                if hand(m) < 0:
                    s = ((a * u + b * v + u) / 2, (c * u + d * v + v) / 2)
                    way = (Fraction(a + 1), Fraction(c)) if (a + 1, c) != (0, 0) else (Fraction(b), Fraction(d + 1))
                    way = (way[0] / abs(way[0] or way[1]), way[1] / abs(way[0] or way[1]))
                    way = way if way > (0, 0) else (-way[0], -way[1])
                    p = ((u - s[0]) / 2, (v - s[1]) / 2)
                    # one name for each line: where it cuts the first axis, or the second one if it runs along the first
                    t = -p[1] / way[1] if way[1] else -p[0] / way[0]
                    foot = (p[0] + t * way[0], p[1] + t * way[1])
                    full = (s[0] % 1, s[1] % 1) in steps
                    if full or (way, foot) not in lines:
                        lines[way, foot] = "mirror" if full else lines.get((way, foot), "glide")
                elif m[:4] != (1, 0, 0, 1):
                    det = (1 - a) * (1 - d) - b * c
                    p = (Fraction((1 - d) * u + b * v) / det, Fraction(c * u + (1 - a) * v) / det)
                    n = {1: 6, 0: 4, -1: 3, -2: 2}[a + d]
                    centres[p] = max(n, centres.get(p, 1))
    return [(k, w, p) for (w, p), k in lines.items()], [(n, p) for p, n in centres.items()]


def signs(c, name, box, a, origin=(0.0, 0.0), r=0.12, glides=True, centres=True, width=1.1):
    """The elements of a group over a box: mirrors orange and broken, glides green with dots, and the filled signs of the turns."""
    B, o = cell(name, a), np.array(origin)
    lines, spots = elements(name)
    drawn, seen = set(), {}
    for kind, way, p in lines:
        if kind == "glide" and not glides:
            continue
        for n in around_box(B, (box[0] - o[0], box[1] - o[1], box[2] - o[0], box[3] - o[1]), 2):
            q, w = o + B @ (np.array([float(x) for x in p]) + np.array(n)), B @ np.array([float(x) for x in way])
            cut = geom.clip_line(q, w, (box[0], box[2], box[1], box[3]))
            if cut is None or math.dist(*cut) < 1e-6:
                continue
            key = tuple(sorted(tuple(round(float(v), 4) + 0.0 for v in e) for e in cut))
            if key not in drawn:
                drawn.add(key)
                c.segment(*cut, color=MIRROR if kind == "mirror" else GLIDE, dash="dashed" if kind == "mirror" else "dotted", width=width if kind == "mirror" else 1.35 * width)
    if centres:
        for n, p in spots:
            for s in around_box(B, (box[0] - o[0], box[1] - o[1], box[2] - o[0], box[3] - o[1]), 2):
                q = o + B @ (np.array([float(x) for x in p]) + np.array(s))
                if inside([q], box, 1e-6):
                    seen[tuple(round(float(v), 4) + 0.0 for v in q)] = n
        for q, n in seen.items():
            mark(c, q, n, r=r)


def points(B, box, origin=(0.0, 0.0)):
    """The points of a lattice in a box, with their two whole numbers."""
    o = np.array(origin)
    all_ = [((i, j), tuple(o + B @ np.array([i, j]))) for i, j in around_box(B, (box[0] - o[0], box[1] - o[1], box[2] - o[0], box[3] - o[1]))]
    return [(n, p) for n, p in all_ if inside([p], box)]


def dots(c, B, box, origin=(0.0, 0.0), r=0.055, color="ink"):
    for _, p in points(B, box, origin):
        c.circle(p, r, color=None, fill=color)


# ---------------------------------------------------------------- floors and walls, cut off at the rim of a box
def cut(pts, box):
    """The part of a filled shape that lies in the box."""
    x0, y0, x1, y1 = box
    for n, at, up in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for i, q in enumerate(pts):
            p = pts[i - 1]
            a, b = up * (p[n] - at), up * (q[n] - at)
            if (a < 0) != (b < 0):
                t = a / (a - b)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
            if b >= 0:
                out.append(q)
        pts = out
        if not pts:
            return []
    return pts


def ring(n, r, start=0.0, at=(0.0, 0.0)):
    """The corners of a regular shape."""
    return [(at[0] + r * math.cos(math.radians(start + 360 * k / n)), at[1] + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]


def smaller(pts, k):
    """The same shape about its own middle, k times as large."""
    m = np.mean(np.array(pts), 0)
    return [tuple(m + k * (np.array(p) - m)) for p in pts]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


R3, BRICK, WHITE, DARK, GREY = math.sqrt(3), "#E8B79A", "#FFFFFF", "#94A3B8", "#CBD5E1"
WIDTH8 = 1 + math.sqrt(2)                                                        # an octagon with sides of the length 1
HEX = ring(6, 1.0, 30)
FIVE_UP = [(-0.5, 0.0), (0.5, 0.0), (GOLD / 2, math.sin(math.radians(72))), (0.0, math.sin(math.radians(72)) + math.sin(math.radians(36))), (-GOLD / 2, math.sin(math.radians(72)))]
FIVE_DOWN = [(x + GOLD / 2, 2 * math.sin(math.radians(72)) + math.sin(math.radians(36)) - y) for x, y in FIVE_UP]


def bricks(shift, high=0.42):
    """Bricks of the length 1, each row moved by `shift` against the row below."""
    return ((1.0, 0.0), (shift, high)), [(rect(0.025, 0.025, 0.975, high - 0.025), BRICK)]


FLOORS = {
    "bricks": bricks(0.5), "stacked": bricks(0.0), "third": bricks(1 / 3),
    "chess": (((1.0, 1.0), (1.0, -1.0)), [(rect(0, 0, 1, 1), DARK), (rect(1, 0, 2, 1), WHITE)]),
    "honeycomb": (((R3, 0.0), (R3 / 2, 1.5)), [(HEX, TILE_A)]),
    "octagons": (((WIDTH8, 0.0), (0.0, WIDTH8)), [(ring(8, math.hypot(0.5, WIDTH8 / 2), 22.5), WHITE), (ring(4, math.sqrt(0.5), 0, (WIDTH8 / 2, WIDTH8 / 2)), DARK)]),
    "herringbone": (((1.0, 1.0), (2.0, -2.0)), [(rect(0.05, 0.05, 1.95, 0.95), BRICK), (rect(2.05, -0.95, 2.95, 0.95), BRICK)]),
    "blocks": (((R3, 0.0), (R3 / 2, 1.5)), [([(0, 0), HEX[k], HEX[k + 1], HEX[(k + 2) % 6]], f) for k, f in ((0, WHITE), (2, GREY), (4, DARK))]),
    "slanted": (((1.0, 0.0), (0.36, 0.8)), [(smaller([(0, 0), (1, 0), (1.36, 0.8), (0.36, 0.8)], 0.93), TILE_B)]),
    "fence": (((0.5, 0.85), (0.5, -0.85)), [(smaller([(0, 0), (0.5, 0.85), (1, 0), (0.5, -0.85)], 0.78), tint("#0D9488", 0.8))]),
    "honeycomb_line": (((R3, 0.0), (R3 / 2, 1.5)), [(HEX, None)]),
    "pentagons": (((GOLD, 0.0), (GOLD / 2, FIVE_DOWN[0][1])), [(FIVE_UP, TILE_A), (FIVE_DOWN, TILE_B)]),
}


def floor(c, name, box, a, origin=(0.0, 0.0), line="ink", width=0.6, ground=None, frame=True):
    """A floor or a wall in a box. a is the length of the unit in centimetres."""
    (p, q), tiles = FLOORS[name]
    B, o = a * np.array([p, q]).T, np.array(origin)
    if ground:
        c.path(rect(*box), closed=True, color=None, fill=ground)
    far = 1 + max(len(tiles), 2)
    for n in around_box(B, (box[0] - o[0], box[1] - o[1], box[2] - o[0], box[3] - o[1]), far):
        s = o + B @ np.array(n)
        for pts, fill in tiles:
            got = cut([tuple(s + a * np.array(v)) for v in pts], box)
            if len(got) > 2:
                c.path(got, closed=True, color=line, fill=fill, width=width)
    if frame:
        c.path(rect(*box), closed=True, color="ink", width=1.0)


def cloth(c, name, box, a, both=(TURN, TURN), line=None, origin=(0.0, 0.0), frame=True, **kw):
    """Like wall(), but cut off at the rim: the copies go on behind the frame."""
    near = (box[0] - a, box[1] - a, box[2] + a, box[3] + a)
    for pts, h in copies(name, near, a, origin=origin, **kw):
        got = cut(pts, box)
        if len(got) > 2:
            c.path(got, closed=True, color=line, fill=both[h < 0], width=0.6)
    if frame:
        c.path(rect(*box), closed=True, color="ink", width=1.0)


def honey(box, a, origin=(0.0, 0.0)):
    """The corners of a honeycomb with sides a: those with a neighbour above, those with one below, and the sides between them."""
    B, inner = a * np.array([(R3, 0.0), (R3 / 2, 1.5)]).T, (box[0] + 0.2, box[1] + 0.2, box[2] - 0.2, box[3] - 0.2)
    up = [p for _, p in points(B, inner, origin)]
    down = [p for _, p in points(B, inner, (origin[0], origin[1] + a))]
    return up, down, [(p, q) for p in up for q in down if abs(math.dist(p, q) - a) < 1e-6]


def foot(c, at, side, size=0.95):
    """A bare foot that points to the right. side is +1 for a left foot and -1 for a right one."""
    sole = [(-0.46, 0.0), (-0.42, 0.12), (-0.3, 0.15), (-0.05, 0.14), (0.15, 0.17), (0.29, 0.15), (0.34, 0.02), (0.31, -0.13), (0.17, -0.19), (0.0, -0.12), (-0.2, -0.06), (-0.32, -0.12), (-0.42, -0.1)]
    c.path([(at[0] + size * x, at[1] + size * side * y) for x, y in sole], closed=True, color=None, fill="#A16207")
    for k, r in enumerate((0.065, 0.05, 0.045, 0.04, 0.034)):
        c.circle((at[0] + size * (0.43 - 0.022 * k), at[1] - size * side * (-0.15 + 0.075 * k)), size * r, color=None, fill="#A16207")


@functools.lru_cache(maxsize=None)
def ice_moves():
    """The 24 moves of ice from the file of its structure: a matrix of whole numbers and a push along the axis in halves of the cell."""
    out = []
    with open(DATA.parent / "F1" / "cod-1538173-ice" / "extract" / "moves.csv", encoding="utf-8") as f:
        for line in f.read().split()[1:]:
            m, push = [], 0
            for part in line.split(";"):
                if part.endswith("1/2"):
                    part, push = part[:-4], 1
                m.append([part.count(k) - 2 * part.count("-" + k) for k in "xyz"])
            out.append((np.array(m), push))
    return out


A_ICE, C_ICE = 4.506, 7.346


def ice(cells, layers=(0, 0)):
    """The oxygen atoms of ice in angstroms, for -cells to cells boxes sideways and the given boxes along the axis."""
    B = np.array([(A_ICE, 0, 0), (-A_ICE / 2, A_ICE * R3 / 2, 0), (0, 0, C_ICE)]).T
    first = {tuple(np.round((m @ np.array([1 / 3, 2 / 3, 0.0618]) + np.array([0, 0, p / 2])) % 1, 4)) for m, p in ice_moves()}
    assert len(first) == 4 and len(ice_moves()) == 24 and sum(p for _, p in ice_moves()) == 12
    return sorted(tuple(float(v) for v in np.round(B @ (np.array(q) + np.array([i, j, k])), 4)) for q in first for i in range(-cells, cells + 1) for j in range(-cells, cells + 1)
                  for k in range(layers[0], layers[1] + 1))


def grey_net(c, B, box, origin=(0.0, 0.0), color="light", width=0.7):
    """The two sets of lines through the points of a lattice."""
    o = np.array(origin)
    for n in around_box(B, (box[0] - o[0], box[1] - o[1], box[2] - o[0], box[3] - o[1]), 1):
        for w in B.T:
            got = geom.clip_line(o + B @ np.array(n), w, (box[0], box[2], box[1], box[3]))
            if got is not None and math.dist(*got) > 1e-6:
                c.segment(*got, color=color, width=width)


# ---------------------------------------------------------------- order without a step
@functools.lru_cache(maxsize=None)
def penrose(rounds, start=0.0):
    """The tiling with two rhombs, cut finer `rounds` times from a wheel of ten half rhombs. It gives the rhombs, each as (thick or not, its
    four corners), and all corners. An edge has the length 1. Halves without a partner at the rim are left out."""
    half = []
    for i in range(10):
        b, c = (np.array([math.cos(t), math.sin(t)]) for t in (math.radians(start + 36 * i - 18), math.radians(start + 36 * i + 18)))
        half.append((0, np.zeros(2), *((c, b) if i % 2 == 0 else (b, c))))
    for _ in range(rounds):
        new = []
        for kind, a, b, c in half:
            if kind == 0:
                p = a + (b - a) / GOLD
                new += [(0, c, p, b), (1, p, c, a)]
            else:
                q, r = b + (a - b) / GOLD, b + (c - b) / GOLD
                new += [(1, r, c, a), (1, q, r, b), (0, r, q, a)]
        half = new
    k = GOLD ** rounds
    pairs = {}
    for kind, a, b, c in half:
        pairs.setdefault(tuple(np.round(k * (b + c) / 2, 5) + 0.0), []).append((kind, a, b, c))
    tiles = []
    for both in pairs.values():
        if len(both) == 2:
            kind, a, b, c = both[0]
            assert np.allclose(both[1][1], b + c - a) and both[1][0] == kind
            tiles.append((kind == 1, [tuple(k * p) for p in (a, b, both[1][1], c)]))
    corners = sorted({tuple(np.round(p, 6) + 0.0) for _, t in tiles for p in t})
    assert all(abs(math.dist(t[i], t[(i + 1) % 4]) - 1) < 1e-6 for _, t in tiles for i in range(4))
    return tiles, corners


def row(rounds):
    """The row of long and short pieces: L becomes LS and S becomes L."""
    w = "L"
    for _ in range(rounds):
        w = "".join({"L": "LS", "S": "L"}[k] for k in w)
    return w


def places(word, long=GOLD, short=1.0):
    """The points between the pieces of a row."""
    out = [0.0]
    for k in word:
        out.append(out[-1] + (long if k == "L" else short))
    return out


def screen(points, reach, n=241):
    """How strongly the waves from all points add up in each direction: 1 when all are in step. The numbers of the grid run from -reach to
    reach, in rounds of the wave for each unit of length."""
    k = np.linspace(-reach, reach, n)
    p = np.array(points)
    a, b = np.exp(2j * np.pi * np.outer(k, p[:, 0])), np.exp(2j * np.pi * np.outer(p[:, 1], k))
    return k, np.abs(a @ b) ** 2 / len(p) ** 2


def spots(points, reach, least, n=321):
    """The bright points on the screen as (place, brightness), each one moved to the top of its hill."""
    k, s = screen(points, reach, n)
    p, h, out = np.array(points), k[1] - k[0], []
    for i in range(1, n - 1):
        for j in range(1, n - 1):
            if s[i, j] >= least and s[i, j] == s[i - 1:i + 2, j - 1:j + 2].max():
                q, best, d = np.array([k[i], k[j]]), s[i, j], h / 2
                for _ in range(14):
                    for w in ((d, 0), (-d, 0), (0, d), (0, -d)):
                        v = abs(np.exp(2j * np.pi * (p @ (q + w))).sum()) ** 2 / len(p) ** 2
                        if v > best:
                            q, best = q + w, v
                    d /= 1.6
                out.append((tuple(q), best))
    return out


def largest_turn_sum(n):
    """The sum of the diagonal for a turn by 360 degrees over n."""
    return 2 * math.cos(2 * math.pi / n)


def check():
    assert len(GROUPS) == 17 and [n for n in range(1, 13) if abs(largest_turn_sum(n) - round(largest_turn_sum(n))) < 1e-9] == [1, 2, 3, 4, 6]
    for g, r in GROUPS.items():
        lines, centres = elements(g)
        kinds = {k for k, _, _ in lines}
        assert ("mirror" in kinds) == (r["mirror"] == "yes") and ("glide" in kinds) == (r["glide"] == "yes"), g
        assert max([n for n, _ in centres], default=1) == int(r["largest_turn"]), g
    assert [len(row(k)) for k in range(7)] == [1, 2, 3, 5, 8, 13, 21] and row(6).count("L") == 13
    tiles, _ = penrose(5)
    thick = sum(t for t, _ in tiles)
    assert abs(thick / (len(tiles) - thick) - GOLD) < 0.08


check()
