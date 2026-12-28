"""Shared by the figures of M2, Chapter 2: cells in space with atoms in them, axes with their signs, and the page in centimetres.

    s = Space(Cell(778.9, 874.3, 1088.3, beta=102.76, up="b"), scale=0.005, at=(3.0, 1.0))
    s.frame(); s.ball((0.2, 0.1, 0.3), "O", 0.12); s.draw(c)

A `Space` holds one cell, a view and its place on the page. What is put into it is drawn from the back to the front. The places are
parts of the edges. The atoms of real crystals come from the data set six-records, and nothing is typed in by hand.
"""

import csv
import functools
import itertools
import math
import os
from fractions import Fraction

import numpy as np
from chb.figlib import LABEL, tint
from chb.figlib import elements as el

HERE = os.path.dirname(os.path.abspath(__file__))
SIX = os.path.join(HERE, "..", "..", "data", "M2", "six-records", "extract")
FIRST, SECOND = "#0F6868", "#C77700"                         # a thing, and the copy that a move makes of it
AXIS, PLANE = "#BE123C", "#1D4ED8"                           # an axis, and a mirror or a glide plane
RIGHT, WRONG, GREY, LIGHT = "#0F6868", "#BE123C", "#6B7280", "#C9CED6"
STRUT = r"\strut "
GOLD = (1 + math.sqrt(5)) / 2


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


# ------------------------------------------------------------------------------------------------ the records
@functools.cache
def rows(name):
    with open(os.path.join(SIX, name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def record(number):
    """The row of cells.csv for one record."""
    return next(r for r in rows("cells") if r["record"] == str(number))


def atoms(number):
    """The atoms of the list of a record: (label, element, place)."""
    return [(r["label"], r["element"], np.array([float(r[k]) for k in "xyz"])) for r in rows("atoms") if r["record"] == str(number)]


def _part(text):
    """One part of a move, such as 1/2-x+y, as (row of the matrix, push)."""
    row, push, text = [0, 0, 0], Fraction(0), text.replace(" ", "").lower().replace("-", "+-")
    for t in filter(None, text.split("+")):
        s = -1 if t.startswith("-") else 1
        t = t.lstrip("-")
        if t in "xyz":
            row["xyz".index(t)] += s
        else:
            push += s * Fraction(t)
    return row, float(push)


@functools.cache
def moves(number):
    """The moves of a record as (matrix, push)."""
    out = []
    for r in rows("moves"):
        if r["record"] == str(number):
            got = [_part(r[k]) for k in "xyz"]
            out.append((np.array([g[0] for g in got], float), np.array([g[1] for g in got])))
    return out


def copies(number, place, near=1e-3):
    """All places in the first cell that the moves make from one place."""
    out = []
    for W, w in moves(number):
        p = (W @ place + w) % 1.0
        p[np.abs(p - 1) < near] = 0.0
        if not any(np.abs((p - q + 0.5) % 1 - 0.5).max() < near for q in out):
            out.append(p)
    return out


# ------------------------------------------------------------------------------------------------ a cell in space
class Cell:
    """Edges in pm and angles in degrees. `up` is the edge that stands upright on the page, c or b."""

    def __init__(self, a, b=None, c=None, alpha=90.0, beta=90.0, gamma=90.0, up="c"):
        self.a, self.b, self.c, self.up = a, b or a, c or a, up
        ca, cb, cg = (math.cos(math.radians(w)) for w in (alpha, beta, gamma))
        sg = math.sin(math.radians(gamma))
        va, vb = np.array([self.a, 0, 0]), self.b * np.array([cg, sg, 0])
        y = (ca - cb * cg) / sg
        vc = self.c * np.array([cb, y, math.sqrt(1 - cb * cb - y * y)])
        M = np.stack([va, vb, vc], axis=1)
        if up == "b":                                        # b upright, a to the right, c towards the reader
            M = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]]) @ M
        self.M = M
        assert np.linalg.det(M) > 0

    @classmethod
    def of(cls, number, up="c"):
        r = record(number)
        return cls(*(100 * float(r[k]) for k in "abc"), *(float(r[k]) for k in ("alpha", "beta", "gamma")), up=up)


class Space:
    """A cell on the page. `scale` is centimetres for one pm, `at` the place of `centre` on the page, turn and tilt the view in degrees."""

    def __init__(self, cell, scale, at, turn=-25.0, tilt=14.0, centre=(0.5, 0.5, 0.5)):
        self.cell, self.scale, self.at = cell, scale, np.array(at, float)
        w, h = math.radians(turn), math.radians(tilt)
        self.right = np.array([math.cos(w), -math.sin(w), 0.0])
        self.eye = np.array([-math.sin(w) * math.cos(h), -math.cos(w) * math.cos(h), math.sin(h)])
        self.over = np.cross(self.eye, self.right)
        self.over /= np.linalg.norm(self.over)
        self.zero = cell.M @ np.array(centre, float)
        self.items = []

    def go(self, p):
        """A place in parts of the edges as a point in space, in pm."""
        return self.cell.M @ np.asarray(p, float)

    def on(self, q):
        """A point in space, in pm, as a point of the page."""
        q = np.asarray(q, float) - self.zero
        return self.at + self.scale * np.array([q @ self.right, q @ self.over])

    def xy(self, p):
        return tuple(self.on(self.go(p)))

    def put(self, q, make, nearer=0.0):
        self.items.append((float(np.asarray(q, float) @ self.eye) + nearer, len(self.items), make))

    def ball(self, p, kind, r, show="none", space=False, colour=None, width=0.5):
        """A ball. kind is an element, or a colour that starts with #."""
        q = np.asarray(p, float) if space else self.go(p)
        x, front = self.on(q), 0.9 * r / self.scale          # the front of the ball hides what ends in its middle
        if kind[0] in "#{" or colour:
            self.put(q, lambda c: c.circle(x, r, n=36, fill=colour or kind, color="ink", width=width), front)
        else:
            self.put(q, lambda c: el.atom(c, x, kind, r=r, show=show, width=width), front)

    def stick(self, p, q, colour, width=2.4, space=False, edge=True):
        """A bond, cut into pieces so that it hides and is hidden in the right order."""
        a, b = (np.asarray(k, float) if space else self.go(k) for k in (p, q))
        for i in range(4):
            u, v = a + (b - a) * i / 4, a + (b - a) * (i + 1) / 4
            x, y = tuple(self.on(u)), tuple(self.on(v))
            def make(c, x=x, y=y):
                if edge:
                    c.segment(x, y, color="ink", width=width + 0.9)
                c.segment(x, y, color=colour, width=width)
            self.put((u + v) / 2 - 1e-3 * self.eye, make)

    def line(self, p, q, colour="ink", width=0.8, dash="solid", n=8, space=False):
        a, b = (np.asarray(k, float) if space else self.go(k) for k in (p, q))
        for i in range(n):
            u, v = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            x, y = tuple(self.on(u)), tuple(self.on(v))
            self.put((u + v) / 2, lambda c, x=x, y=y: c.segment(x, y, color=colour, width=width, dash=dash))

    def face(self, corners, fill, edge="ink", width=0.5, space=False, opacity=None):
        pts = [np.asarray(k, float) if space else self.go(k) for k in corners]
        flat = [tuple(self.on(p)) for p in pts]
        self.put(sum(pts) / len(pts), lambda c: c.path(flat, closed=True, fill=fill, color=edge, width=width, opacity=opacity))

    def frame(self, lo=(0, 0, 0), hi=(1, 1, 1), colour=GREY, width=0.8, hidden=True):
        """The box from one corner to the other. The edges at the corner that lies farthest from the eye are dashed."""
        lo, hi = np.array(lo, float), np.array(hi, float)
        corners = [np.array(k) for k in itertools.product((0, 1), repeat=3)]
        def at(k):
            return lo + k * (hi - lo)
        far = min(corners, key=lambda k: float(self.go(at(k)) @ self.eye))
        for k in corners:
            for j in range(3):
                if k[j] == 0:
                    m = k.copy()
                    m[j] = 1
                    back = hidden and (tuple(k) == tuple(far) or tuple(m) == tuple(far))
                    if back:
                        x, y = self.xy(at(k)), self.xy(at(m))
                        self.items.append((-1e9, len(self.items), lambda c, x=x, y=y: c.segment(x, y, color=colour, width=width * 0.8, dash="dashed")))
                    else:
                        self.line(at(k), at(m), colour, width)

    def names(self, c, which="abc", gap=0.28, lo=(0, 0, 0), colour="mutedtext"):
        """The letters of the edges, beside the middle of an edge at the corner lo, on the side away from the middle of the box."""
        middle = np.array(self.xy((0.5, 0.5, 0.5)))
        for k in which:
            j = "abc".index(k)
            best = None
            for other in itertools.product((0, 1), repeat=2):    # the edge of this direction that lies farthest out, towards the eye
                p = np.insert(np.array(other, float), j, 0.5) + np.array(lo)
                x = np.array(self.xy(p))
                rank = (float(self.go(p) @ self.eye) / 1000 + 0.6 * np.linalg.norm(x - middle) - 0.8 * x[1] + (-0.8 * x[0] if j == "abc".index(self.cell.up) else 0))
                if best is None or rank > best[0]:
                    best = (rank, x)
            x = best[1]
            d = (x - middle) / np.linalg.norm(x - middle)
            c.label(tuple(x + gap * d), k, pos="center", color=colour)

    def draw(self, c):
        for _, _, make in sorted(self.items, key=lambda t: (t[0], t[1])):
            make(c)
        self.items = []


# ------------------------------------------------------------------------------------------------ signs and bodies
def sign(c, at, order, r=0.13, colour=AXIS, screw=False):
    """The mark of an axis: a lens for 2, a triangle for 3, a square for 4, a hexagon for 6."""
    x, y = at
    if order == 2:
        t = np.radians(np.linspace(-60, 60, 15))
        R = r / math.sin(math.radians(60))
        half = [(x + R * (math.cos(w) - 0.5), y + R * math.sin(w)) for w in t]
        pts = half + [(2 * x - p[0], 2 * y - p[1]) for p in half]
    else:
        start = {3: 90, 4: 45, 6: 0}[order]
        pts = [(x + r * math.cos(math.radians(start + 360 * i / order)), y + r * math.sin(math.radians(start + 360 * i / order))) for i in range(order)]
    c.path(pts, closed=True, fill=colour, color=colour, width=0.5, layer=LABEL)


def body(s, q, way, big, small, r=0.2, far=130.0):
    """A big ball with a small one that shows where it points. q and way are in space, in pm. big and small are colours."""
    q, way = np.asarray(q, float), np.asarray(way, float)
    way = way / np.linalg.norm(way) * far
    s.stick(q, q + way, small, width=1.8, space=True)
    s.ball(q, big, r, space=True)
    s.ball(q + way, small, r * 0.55, space=True)


def bonds(places, number, reach=None):
    """Pairs of atoms of one molecule that are bonded, from the distances in the cell of the record. Lengths in pm."""
    M, reach = Cell.of(number).M, reach or {"CC": 165, "CO": 155, "OC": 155}
    out = []
    for i, j in itertools.combinations(range(len(places)), 2):
        d = np.linalg.norm(M @ (places[i][2] - places[j][2]))
        if d < reach.get(places[i][1] + places[j][1], 0):
            out.append((i, j))
    return out


def molecule(s, places, pairs, r=0.1, light=0.0, width=2.0):
    """A molecule from (label, element, place). light mixes the colours with white, for a copy."""
    def ink(e):
        return tint(el.colour(e), light) if light else el.colour(e)
    for i, j in pairs:
        m = (places[i][2] + places[j][2]) / 2
        for k in (i, j):
            s.stick(places[k][2], m, ink(places[k][1]), width)
    for _, e, p in places:
        s.ball(p, e, r if e != "O" else r * 1.1, colour=ink(e))


def foot(c, at, side, size=0.95, colour="#A16207"):
    """The print of a shoe that points to the right. side is +1 for a left shoe and -1 for a right one."""
    for x0, a, b in ((0.13, 0.31, 0.165), (-0.34, 0.125, 0.125)):
        oval = [(x0 + a * math.cos(math.radians(w)), b * math.sin(math.radians(w)) * (1 + 0.25 * math.cos(math.radians(w)))) for w in range(0, 360, 12)]
        c.path([(at[0] + size * x, at[1] + size * side * (y - 0.45 * max(x, 0) ** 2)) for x, y in oval], closed=True, color=None, fill=colour)


def ring(n, r, start=0.0, at=(0.0, 0.0)):
    """The corners of a regular polygon."""
    return [(at[0] + r * math.cos(math.radians(start + 360 * i / n)), at[1] + r * math.sin(math.radians(start + 360 * i / n))) for i in range(n)]


# ------------------------------------------------------------------------------------------------ order without a repeat, as in F7, Chapter 13
@functools.cache
def penrose(rounds, start=0.0):
    """The tiling with two rhombs, cut finer `rounds` times from a wheel of ten half rhombs: the rhombs, each as (thick or not, its
    four corners), and all corners. An edge has the length 1."""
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
    k, pairs, tiles = GOLD ** rounds, {}, []
    for kind, a, b, c in half:
        pairs.setdefault(tuple(np.round(k * (b + c) / 2, 5) + 0.0), []).append((kind, a, b, c))
    for both in pairs.values():
        if len(both) == 2:
            kind, a, b, c = both[0]
            tiles.append((kind == 1, [tuple(k * p) for p in (a, b, both[1][1], c)]))
    corners = sorted({tuple(np.round(p, 6) + 0.0) for _, t in tiles for p in t})
    return tiles, corners


def spots(points, reach, least, n=321):
    """The bright points on a screen as (place, brightness), 1 when the waves from all points are in step."""
    k = np.linspace(-reach, reach, n)
    p = np.array(points)
    s = np.abs(np.exp(2j * np.pi * np.outer(k, p[:, 0])) @ np.exp(2j * np.pi * np.outer(p[:, 1], k))) ** 2 / len(p) ** 2
    return [((k[i], k[j]), s[i, j]) for i in range(1, n - 1) for j in range(1, n - 1)
            if s[i, j] >= least and s[i, j] == s[i - 1:i + 2, j - 1:j + 2].max()]
