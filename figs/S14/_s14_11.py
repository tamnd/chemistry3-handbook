"""Shared by the figures of S14, Chapter 11: nets of atoms in space with near atoms dark and far ones pale, the places of the
atoms in diamond, graphite, the balls of 60 and 70 atoms and a tube, and flat cuts through nets.

Lengths of the nets are in units of 100 pm. Every place is computed from the edges of the boxes, 356.68 pm for diamond and
246.4 pm and 671.1 pm for graphite. A bond is a line, and it is no thing. The balls are drawn too small, so that the net shows.
"""

import math
from itertools import pairwise, product

import numpy as np
from _s14 import GIANT, LONE, MARK, MOLECULAR, page, tint
from _s14_02 import PAPER, STEEL, STRUT, View

from chb.figlib import FILL, FULL, elements

EDGE, FLAT, GAP = 3.5668, 1.4226, 3.3555            # diamond: the box; graphite: atom to atom, layer to layer
BOND = EDGE * 3 ** 0.5 / 4
CARBON, LINE, LIGHT = "#30363D", "#4B5563", "#E5E7EB"
assert (round(BOND, 3), round(GAP / FLAT, 1), round(FLAT * 3 ** 0.5, 3)) == (1.544, 2.4, 2.464)


def near(points, length, tol=0.12):
    """The pairs of points that stand `length` apart."""
    p = np.asarray(points, float)
    d = np.linalg.norm(p[:, None] - p[None], axis=2)
    return [(int(i), int(j)) for i, j in zip(*np.where(np.abs(d - length) < tol * length), strict=True) if i < j]


def diamond(n=2):
    """The places of diamond in n boxes each way, with the corners and faces at the upper ends."""
    face = [(0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)]
    out = set()
    for cell in product(range(n + 1), repeat=3):
        for f in face:
            for s in (0.0, 0.25):
                q = tuple(a + b + s for a, b in zip(cell, f, strict=True))
                if max(q) <= n + 1e-9:
                    out.add(q)
    return [tuple(EDGE * x for x in q) for q in sorted(out)]


def around(kind):
    """The four directions from an atom of diamond to its neighbours, one bond long. kind 0 or 1."""
    q = EDGE / 4 * (1 if kind == 0 else -1)
    return [(q, q, q), (q, -q, -q), (-q, q, -q), (-q, -q, q)]


def grown(steps):
    """An atom of diamond at (0, 0, 0) and its neighbours after some steps: the places, their step, the bonds, and the bonds
    that still go on as (atom, end)."""
    places, level, bonds, seen = [(0.0, 0.0, 0.0)], [0], [], {(0, 0, 0): 0}
    k = 0
    while k < len(places):
        if level[k] < steps:
            for d in around(level[k] % 2):
                q = tuple(a + b for a, b in zip(places[k], d, strict=True))
                key = tuple(round(20 * x) for x in q)
                if key not in seen:
                    seen[key] = len(places)
                    places.append(q)
                    level.append(level[k] + 1)
                if (seen[key], k) not in bonds:
                    bonds.append((k, seen[key]))
        k += 1
    stubs = []
    for i, p in enumerate(places):
        if level[i] == steps:
            for d in around(level[i] % 2):
                q = tuple(a + b for a, b in zip(p, d, strict=True))
                if tuple(round(20 * x) for x in q) not in seen or steps == 0:
                    stubs.append((i, tuple(a + 0.45 * b for a, b in zip(p, d, strict=True))))
    return places, level, bonds, stubs


def sheet(nx, ny, z=0.0, shift=(0.0, 0.0), keep=None):
    """The places of one layer of graphite, about nx rings wide and ny rings deep, with their mean at `shift`."""
    w, h = FLAT * 3 ** 0.5, 1.5 * FLAT
    pts = []
    for j in range(-1, ny + 1):
        for i in range(-1, nx + 2):
            x, y = i * w + (w / 2 if j % 2 else 0), j * h
            pts += [(x, y), (x, y + FLAT)]
    cx, cy = nx * w / 2, (ny - 1) * h / 2 + FLAT / 2
    pts = [(x - cx, y - cy) for x, y in pts]
    pts = [q for q in pts if (keep(*q) if keep else abs(q[0]) <= nx * w / 2 + 0.7 and abs(q[1]) <= ny * h / 2 + 0.6)]
    links = near(pts, FLAT)
    while True:                                     # an atom with one line is no part of a ring
        count = [sum(k in b for b in links) for k in range(len(pts))]
        if min(count) > 1:
            break
        pts = [q for q, m in zip(pts, count, strict=True) if m > 1]
        links = near(pts, FLAT)
    return [(x + shift[0], y + shift[1], z) for x, y in pts], links


def ball60():
    """The places of the ball of 60 atoms with a ring of five on top, with the mean bond of 140 pm."""
    g = (1 + 5 ** 0.5) / 2
    pts = set()
    for base in ((0, 1, 3 * g), (1, 2 + g, 2 * g), (g, 2, 2 * g + 1)):
        for signs in product((-1, 1), repeat=3):
            q = [a * s for a, s in zip(base, signs, strict=True)]
            for k in range(3):
                pts.add(tuple(round(x, 6) + 0.0 for x in q[k:] + q[:k]))
    p = 0.70 * np.array(sorted(pts))
    assert len(p) == 60
    five = rings(near(p, 1.4), 5)[0]
    up = p[list(five)].mean(0)
    return turned(p, up / np.linalg.norm(up))


def turned(p, up):
    """The points, turned so that the direction `up` points along z."""
    a = np.cross(up, (0.3, 1.0, 0.2))
    a /= np.linalg.norm(a)
    return np.stack([p @ a, p @ np.cross(up, a), p @ up], axis=1)


def rings(bonds, n):
    """All shortest rings of n atoms in a net, each as a tuple in order."""
    to = {}
    for i, j in bonds:
        to.setdefault(i, set()).add(j)
        to.setdefault(j, set()).add(i)
    out = set()

    def go(path):
        if len(path) == n:
            if path[0] in to[path[-1]] and path[1] < path[-1]:
                out.add(tuple(path))
            return
        for q in to[path[-1]]:
            if q > path[0] and q not in path and not any(q in to[r] for r in path[1:-1]) and (len(path) == n - 1 or len(path) < 2 or q not in to[path[0]]):
                go([*path, q])

    for i in sorted(to):
        go([i])
    return sorted(out)


def ball70():
    """The places of the ball of 70 atoms with its long axis along z: two halves of the ball of 60 and a belt of ten atoms,
    pulled to equal bonds by springs."""
    p = ball60()
    top = p[p[:, 2] > 0]
    assert len(top) == 30
    low = sorted(range(30), key=lambda k: top[k, 2])[:10]
    low.sort(key=lambda k: math.atan2(top[k, 1], top[k, 0]))
    upper = top + (0, 0, 1.2 - top[low, 2].mean())
    belt = np.array([(3.55 * math.cos(a), 3.55 * math.sin(a), 0.0) for a in (math.atan2(top[k, 1], top[k, 0]) for k in low)])
    q = np.concatenate([upper, upper * (1, 1, -1), belt])
    bonds = near(top, 1.4)
    bonds += [(i + 30, j + 30) for i, j in bonds]
    joined = {frozenset(b) for b in bonds}
    for m in range(10):
        i, j = low[m], low[(m + 1) % 10]
        bonds += [(low[m], 60 + m), (low[m] + 30, 60 + m)]
        if frozenset((i, j)) not in joined:
            bonds.append((60 + m, 60 + (m + 1) % 10))
    ij = np.array(bonds)
    ends = {i: [] for i in range(70)}
    for i, j in bonds:
        ends[i].append(j)
        ends[j].append(i)
    second = np.array(sorted({tuple(sorted(x)) for v in ends.values() for x in ((v[0], v[1]), (v[0], v[2]), (v[1], v[2]))}))
    five = {frozenset(x) for r in rings(bonds, 5) for x in product(r, repeat=2)}
    want = np.array([2.27 if frozenset(map(int, x)) in five else 2.45 for x in second])
    for _ in range(4000):
        f = np.zeros_like(q)
        for pairs, length, k in ((ij, 1.41, 0.2), (second, want, 0.06)):
            d = q[pairs[:, 1]] - q[pairs[:, 0]]
            r = np.linalg.norm(d, axis=1)
            g = (k * (r - length) / r)[:, None] * d
            np.add.at(f, pairs[:, 0], g)
            np.add.at(f, pairs[:, 1], -g)
        q += f
    assert len(bonds) == 105 and (len(rings(bonds, 5)), len(rings(bonds, 6))) == (12, 25)
    return q - q.mean(0), bonds


def fog(colour, near_by, most=0.62):
    """The colour of a thing, paler the farther it is. near_by is 1 in front and 0 at the back."""
    return tint(colour, most * (1 - near_by))


def paint(c, view, atoms, bonds=(), stubs=(), r=0.13, colour=CARBON, line=LINE, width=2.0, colours=None, lines=None, most=0.62, faces=(), depth=None):
    """A net in space: far things first, and paler. atoms are places, bonds pairs of them, stubs (atom, end) lines that go on.
    colours and lines give single atoms and bonds a colour, faces are (atoms, colour) for a filled ring."""
    p = [tuple(map(float, q)) for q in atoms]
    z = [view.depth(q) for q in p]
    lo, hi = depth or (min(z), max(z))
    if hi - lo < 1e-6:
        lo, hi = lo - 1, hi

    def u(d):
        return min(1.0, max(0.0, (d - lo) / (hi - lo)))

    todo = []
    for i, q in enumerate(p):
        todo.append((z[i], 1, q, (colours or {}).get(i, colour)))
    for k, (i, j) in enumerate(bonds):
        a, b = (p[i], p[j]) if z[i] < z[j] else (p[j], p[i])
        todo.append(((z[i] + z[j]) / 2, 0, (a, b, True), (lines or {}).get(k, line)))
    for i, end in stubs:
        b = view.depth(end)
        a, e, cut = (p[i], end, True) if b > z[i] else (end, p[i], False)
        todo.append(((z[i] + b) / 2, 0, (a, e, cut), line))
    for ids, tone in faces:
        todo.append((min(z[i] for i in ids) - 0.5, 2, [p[i] for i in ids], tone))     # behind its own atoms and lines
    for d, kind, what, tone in sorted(todo, key=lambda t: t[0]):
        if kind == 1:
            c.circle(view(what), r * (0.88 + 0.16 * u(d)), n=36, fill=fog(tone, u(d), most), color="white", width=0.6)
        elif kind == 2:
            c.polygon([view(q) for q in what], fill=fog(tone, u(d), most), color=None)
        else:
            a, b, cut = what
            if cut:                                 # the line starts at the surface of the far ball
                long = math.dist(a, b)
                s = min(0.45, 0.9 * r / view.s / long)
                a = tuple(x + s * (y - x) for x, y in zip(a, b, strict=True))
            c.segment(view(a), view(b), color="white", width=width + 1.4)
            c.segment(view(a), view(b), color=fog(tone, u(d), most), width=width)


def edges(c, view, corner, size, colour=STEEL, width=0.9):
    """The twelve edges of a box."""
    for axis in range(3):
        for s, t in product((0, 1), repeat=2):
            q = [s, t]
            q.insert(axis, 0)
            e = list(q)
            e[axis] = 1
            c.segment(view([a + size * b for a, b in zip(corner, q, strict=True)]), view([a + size * b for a, b in zip(corner, e, strict=True)]),
                      color=colour, width=width)


AWAY = {0: (90, 210, 330), 1: (270, 30, 150)}       # the three directions in a flat net of sixes


def step(p, angle, r):
    a = math.radians(angle)
    return p[0] + r * math.cos(a), p[1] + r * math.sin(a)


def sixes(b, size, at=(0.0, 0.0)):
    """The knots of a flat net of sixes with the distance b, over a square with the edge `size`, each with its kind."""
    w, h, out = b * 3 ** 0.5, 1.5 * b, []
    for j in range(-2, int(size / h) + 3):
        for i in range(-2, int(size / w) + 3):
            x, y = i * w + (w / 2 if j % 2 else 0) + at[0], j * h + at[1]
            out += [(x, y, 0), (x, y + b, 1)]
    return out


def frame(c, x, y, w, h, words=""):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="muted", width=0.7)
    if words:
        c.text((x + w / 2, y - 0.36), STRUT + words)


def clip(p, q, x, y, w, h):
    """The piece of the line from p to q that lies in the box, or None."""
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for d, a, lo, hi in ((dx, p[0], x, x + w), (dy, p[1], y, y + h)):
        if abs(d) < 1e-9:
            if not lo <= a <= hi:
                return None
            continue
        s, t = sorted(((lo - a) / d, (hi - a) / d))
        t0, t1 = max(t0, s), min(t1, t)
    return ((p[0] + t0 * dx, p[1] + t0 * dy), (p[0] + t1 * dx, p[1] + t1 * dy)) if t0 < t1 - 1e-6 else None


def line(c, p, q, box, colour=LINE, width=1.8):
    s = clip(p, q, *box)
    if s:
        c.segment(*s, color=colour, width=width)


def inside(p, box, m):
    x, y, w, h = box
    return x + m <= p[0] <= x + w - m and y + m <= p[1] <= y + h - m


def quartz(c, box, b=1.25, at=(0.0, 0.0), r=(0.25, 0.19), pick=None):
    """A flat cut through quartz: silicon at the knots of a net of sixes, oxygen on the middle of each line. The lines go on
    to the frame. Gives the silicon and the oxygen atoms that are drawn."""
    x, y, w, h = box
    knots = [(px + x, py + y, k) for px, py, k in sixes(b, max(w, h), at)]
    shown = [q for q in knots if inside(q, box, r[0] + 0.06)]
    drawn = {}
    for px, py, k in shown:
        for e in AWAY[k]:
            o = step((px, py), e, b / 2)
            key = (round(o[0], 2), round(o[1], 2))
            line(c, (px, py), step((px, py), e, b), box)
            if inside(o, box, r[1] + 0.04):
                drawn[key] = o
    for o in drawn.values():
        elements.atom(c, o, "O", r=r[1], show="none")
    for px, py, _ in shown:
        elements.atom(c, (px, py), "Si", r=r[0], show="none")
    return [q[:2] for q in shown], list(drawn.values())


def squares(c, box, n=4, r=0.2, colour=CARBON):
    """A net with four neighbours for each atom, drawn flat. The lines go on to the frame."""
    x, y, w, h = box
    a = w / n
    m = round(h / a)
    for i in range(n):
        line(c, (x + (i + 0.5) * a, y), (x + (i + 0.5) * a, y + h), box)
    for j in range(m):
        line(c, (x, y + (j + 0.5) * a), (x + w, y + (j + 0.5) * a), box)
    out = [(x + (i + 0.5) * a, y + (j + 0.5) * a) for i in range(n) for j in range(m)]
    for p in out:
        c.circle(p, r, n=36, fill=colour, color="white", width=0.6)
    return out


def three_nets(c, height, solved=False):
    """Flat cuts through diamond, a layer of graphite and quartz, called A, B and C. solved picks out an atom of each kind."""
    page(c, FULL, height)
    w, h, y = 4.2, 3.35, height * 2.54 - 3.4
    names = ("diamond or silicon", "graphite", "quartz")
    for k, name in enumerate("ABC"):
        x = 0.05 + k * (w + 0.35)
        box = (x, y, w, h)
        picked = []
        if name == "A":
            p = squares(c, box, n=5, r=0.17)
            a = w / 5
            picked = [(p[9], [(1, 0), (0, 1), (-1, 0), (0, -1)], a, CARBON, 0.17)]
            assert len(p) == 20
        elif name == "B":
            b = 0.74
            knots = [(px + x, py + y, m) for px, py, m in sixes(b, w, (0.17, -0.1))]
            for px, py, m in knots:
                for e in AWAY[m]:
                    line(c, (px, py), step((px, py), e, b), box)
            shown = [q for q in knots if inside(q, box, 0.12)]
            for q in shown:
                c.circle(q[:2], 0.15, n=36, fill=CARBON, color="white", width=0.6)
            mid = min(shown, key=lambda q: math.hypot(q[0] - x - w / 2, q[1] - y - h / 2))
            picked = [(mid[:2], [step((0, 0), e, 1) for e in AWAY[mid[2]]], b, CARBON, 0.15)]
        else:
            a = w / 4
            m = round(h / a)
            for i in range(4):
                line(c, (x + (i + 0.5) * a, y), (x + (i + 0.5) * a, y + h), box)
            rows = [y + h / 2 + (j - (m - 1) / 2) * a for j in range(m)]
            for v in rows:
                line(c, (x, v), (x + w, v), box)
            for i in range(4):
                for v in rows:
                    p = (x + (i + 0.5) * a, v)
                    c.circle(p, 0.2, n=36, fill=CARBON, color="white", width=0.6)
                    for q in ((p[0] + a / 2, v), (p[0], v + a / 2), (p[0] - a / 2, v), (p[0], v - a / 2)):
                        if inside(q, box, 0.1):
                            c.circle(q, 0.13, n=36, fill=LIGHT, color=CARBON, width=0.8)
            p = (x + 1.5 * a, rows[1])
            picked = [(p, [(1, 0), (0, 1), (-1, 0), (0, -1)], a / 2, CARBON, 0.2), ((x + 3 * a, rows[1]), [(1, 0), (-1, 0)], a / 2, LIGHT, 0.13)]
        if solved:
            for p, ways, reach, tone, r in picked:
                for d in ways:
                    c.segment(p, (p[0] + (reach - 0.13) * d[0], p[1] + (reach - 0.13) * d[1]), color=LONE, width=3.4)
                c.circle(p, r + 0.05, n=36, fill=tone, color=LONE, width=2.0)
            c.text((x + w / 2, y - 0.8), STRUT + names[k])
            words = ("4 neighbours", "3 neighbours", "4 for dark, 2 for light")[k]
            c.text((x + w / 2, y - 1.3), STRUT + words, color=LONE)
        frame(c, x, y, w, h)
        c.text((x + w / 2, y - 0.36), STRUT + rf"\textbf{{{name}}}")


def carbon_dioxide(c, p, turn, reach=0.5, r=0.21):
    """A molecule of carbon dioxide with its two double lines."""
    across = (-math.sin(math.radians(turn)) * 0.07, math.cos(math.radians(turn)) * 0.07)
    for end in (turn, turn + 180):
        q = step(p, end, reach)
        for s in (-1, 1):
            c.segment((p[0] + s * across[0], p[1] + s * across[1]), (q[0] + s * across[0], q[1] + s * across[1]), width=1.2)
        elements.atom(c, q, "O", r=r, show="none")
    elements.atom(c, p, "C", r=r, show="none")


__all__ = ["AWAY", "BOND", "CARBON", "EDGE", "FILL", "FLAT", "GAP", "GIANT", "LINE", "LONE", "MARK", "MOLECULAR", "PAPER", "STEEL", "STRUT", "View",
           "around", "ball60", "ball70", "carbon_dioxide", "clip", "diamond", "edges", "fog", "frame", "grown", "inside", "line", "math", "near", "page",
           "paint", "pairwise", "quartz", "rings", "sheet", "sixes", "squares", "step", "three_nets", "tint"]
