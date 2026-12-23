"""Shared by the figures of S14, Chapter 6: shapes in space with orange drops for the lone pairs, flat Lewis structures with
places by hand, wedges and dashes, the balloons, the cube with four marked corners, and the measured angles of the text.

The view is that of chb.figlib.models: x goes right, y goes up, z comes toward the reader. A unit is a centimetre.
"""

import itertools
import math

import numpy as np
from _s14 import LONE, MARK, SHARED, pair
from chb.figlib import FILL, domains, elements, models, molecules, tint

IDEAL = math.degrees(math.acos(-1 / 3))
assert round(IDEAL, 1) == 109.5
BALLOON = ("#C8553D", "#E0A33A", "#3F7CAC", "#6A994E")
# The angles of the text, in degrees (NIST CCCBDB, Release 22).
ANGLE = {"CH4": 109.5, "NH3": 106.7, "H2O": 104.5, "H2S": 92.1, "PH3": 93.3, "SO2": 119.5, "O3": 116.8, "H2CO": 116.1,
         "CH3OH": 108.9, "C2H5OH": 105.4, "NF3": 102.4, "CHCl3": 110.9, "CH3Cl": 108.2, "C2H4": 117.6, "H2Se": 90.9}


def mol(name):
    return molecules.structure(f"structures/{name}.yaml")


def near(c, m, triple, degrees, by=0.3):
    """Stops the drawing when the record of a molecule does not have the angle of the text."""
    found = domains.angle(m, *triple)
    assert abs(found - degrees) < by, (found, degrees)


# ------------------------------------------------------------------------------------------ shapes in space
def solid(c, m, turn=0.0, tilt=0.0, scale=0.8, at=(0.0, 0.0), lone="centre", more=(), **more_of):
    """A molecule from its record, with its lone pairs as orange drops. lone=() leaves them out."""
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    parts, places = list(more), np.array(models.mo.solid(m)[1])
    for i, (found, single) in domains.lone(m, lone).items():
        assert not single
        parts += [domains.lobe(c, places[i - 1], d, view, fill=LONE) for d in found]
    domains.molecule(c, m, turn, tilt, scale, at, lobes=(), more=parts, **more_of)


def built(c, atoms, bonds, turn=0.0, tilt=0.0, scale=0.86, at=(0.0, 0.0), more=(), k=1.0):
    """A molecule from (symbol, (x, y, z)) in angstroms and (i, j, order). k makes the balls larger. more has other parts."""
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    balls = [(np.asarray(p, float), s, k * models.radius(s)) for s, p in atoms]
    parts = list(more)
    for i, j, order in bonds:
        p, q = balls[i][0], balls[j][0]
        u = (q - p) / np.linalg.norm(q - p)
        a, b = (models._place(w, **view)[0] for w in (p + (balls[i][2] - 0.05) * u, q - (balls[j][2] - 0.05) * u))
        v = b - a
        w = np.array([-v[1], v[0]]) / max(float(np.linalg.norm(v)), 1e-6)
        for n in range(order):
            s = 0.15 * scale * (n - (order - 1) / 2) * w
            parts.append((models.view((p + q) / 2, turn, tilt)[2], lambda a=a + s, b=b + s: c.segment(a, b, width=1.6)))
    parts += [domains._ball(c, *ball, view, balls) for ball in balls]
    c.fixed = 1.0
    models._paint(parts)
    return lambda p: models._place(np.asarray(p, float), **view)[0]


def bent(degrees, pairs=2):
    """Two bonds on the page, with the angle between them, that open downward, and the best places for the lone pairs."""
    a = math.radians(degrees / 2)
    two = np.array([(-math.sin(a), -math.cos(a), 0), (math.sin(a), -math.cos(a), 0)])
    return np.concatenate([two, domains.spread(two, pairs)])


def pyramid(degrees, start=-10.0, pair_=True):
    """Three bonds downward with the angle between each two of them, and the lone pair on top."""
    s = math.sqrt((1 - math.cos(math.radians(degrees))) / 1.5)
    three = [(s * math.sin(t), -math.sqrt(1 - s * s), s * math.cos(t)) for t in np.radians(start + 120 * np.arange(3))]
    assert abs(math.degrees(math.acos(float(np.dot(three[0], three[1])))) - degrees) < 1e-6
    return np.array(three + ([(0, 1, 0)] if pair_ else []))


def on_paper(swing=20.0):
    """A tetrahedron for a drawing with a wedge: up and left (nearly) on the page, one toward the reader, one away."""
    e = np.array([math.cos(math.radians(-35.26)), math.sin(math.radians(-35.26)), 0.0])
    f = np.array([-e[1], e[0], 0.0])
    h, w = math.radians(IDEAL / 2), math.radians(swing)
    z = np.array([0, 0, 1.0])
    f2, z2 = math.cos(w) * f + math.sin(w) * z, math.cos(w) * z - math.sin(w) * f
    out = np.array([-math.cos(h) * e + math.sin(h) * f2, -math.cos(h) * e - math.sin(h) * f2,
                    math.cos(h) * e + math.sin(h) * z2, math.cos(h) * e - math.sin(h) * z2])
    assert all(abs(math.degrees(math.acos(float(u @ v))) - IDEAL) < 1e-6 for u, v in itertools.combinations(out, 2))
    return out


def shape(c, n, lone=0, turn=20.0, tilt=12.0, scale=0.86, at=(0.0, 0.0), centre="A", ends="X", hide=False, places=None,
          grey=False, bond=1.35, marks=(), orders=None, arrows=None, total=None, gap=0.5, size=0.9, radii=(0.36, 0.3)):
    """n groups round one atom at their best places, and `lone` of them are orange drops, or left out with hide=True.
    grey draws balls without letters. places has other unit vectors, the bonds first. marks has pairs of bonds, with a text
    and a radius if you like. orders has the order of each bond. arrows has for each bond 1 for an arrow away from the
    middle, -1 for one toward it, or 0. total = (from, factor) draws their sum, computed, from a point beside the drawing.
    Gives the sum."""
    bonds, free = domains.directions(n, lone) if places is None else (np.asarray(places, float)[:n - lone],
                                                                      np.asarray(places, float)[n - lone:])
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    ends = [ends] * len(bonds) if isinstance(ends, str) else list(ends)
    zero, (rc, r) = np.zeros(3), radii
    parts = [] if hide else [domains.lobe(c, zero, d, view, fill=LONE) for d in free]
    balls = [(zero, centre, rc)] + [(bond * d, s, r) for d, s in zip(bonds, ends, strict=True)]
    for d, order in zip(bonds, orders or [1] * len(bonds), strict=True):
        a, b = (models._place(s * d, **view)[0] for s in (rc - 0.05, bond - r + 0.05))
        v = b - a
        far = float(np.linalg.norm(v))
        w = np.array([-v[1], v[0]]) / far if far > 1e-6 else np.zeros(2)
        for k in range(order):
            s = 0.13 * scale * (k - (order - 1) / 2) * w
            parts.append((models.view(d * bond / 2, turn, tilt)[2], lambda a=a + s, b=b + s: c.segment(a, b, width=1.6)))
    if grey:
        for k, (p, _, r_) in enumerate(balls):
            q, z, f = models._place(p, **view)
            parts.append((z, lambda q=q, r=r_ * scale * f, k=k: c.circle(
                q, r, n=48, fill=tint("#4B5563", 0.35 if k == 0 else 0.72), color="ink", width=0.8)))
    else:
        parts += [domains._ball(c, *b, view, balls) for b in balls]
    allp = np.concatenate([bond * bonds, [zero]])
    parts += domains._marks(c, allp, view, [(i, len(bonds) + 1, j, *t) for i, j, *t in marks])
    whole = np.zeros(3)
    if arrows:
        whole = sum((s * d for s, d in zip(arrows, bonds, strict=True)), np.zeros(3))
        middle = np.mean([models._place(p, **view)[0] for p in allp], axis=0)
        for s, d in zip(arrows, bonds, strict=True):
            a, b = (models._place((bond / 2 - k * s * size / 2) * d, **view)[0] for k in (1, -1))
            if s == 0 or np.linalg.norm(b - a) < 0.1:
                continue
            n_ = np.array([(b - a)[1], (a - b)[0]]) / np.linalg.norm(b - a)
            side = float(n_ @ ((a + b) / 2 - middle))
            n_ = -n_ if side < -0.03 or (abs(side) <= 0.03 and n_[1] < 0) else n_
            parts.append((99, lambda a=a + gap * scale * n_, b=b + gap * scale * n_: c.arrow(a, b, width=1.0)))
        if total and np.linalg.norm(whole) > 1e-6:
            foot, k = np.asarray(total[0], float), total[1]
            tip = foot + k * models.view(whole, turn, tilt)[:2]
            parts.append((99, lambda: c.arrow(foot, tip, color=MARK, width=2.4)))
    c.fixed = 1.0
    models._paint(parts)
    return whole


# ------------------------------------------------------------------------------------------ flat drawings
def letter(c, p, symbol, size="", colour=None):
    c.label(p, rf"\mathrm{{{symbol}}}", pos="center", size=size, color=colour or elements.word_colour(symbol))


def flat(c, at, atoms, bonds, lone=(), bond=1.0, gap=0.24, colour=SHARED, size="", pairs=True):
    """A Lewis structure with places by hand. atoms has (symbol, x, y) in bonds from `at`. bonds has (i, j, order). lone has
    (atom, direction in degrees) for each lone pair, counted from 0. Gives the places."""
    place = [np.asarray(at, float) + bond * np.array([x, y], float) for _, x, y in atoms]
    for i, j, order in bonds:
        p, q = place[i], place[j]
        v = (q - p) / np.linalg.norm(q - p)
        w = np.array([-v[1], v[0]])
        for k in range(order):
            s = 0.1 * (k - (order - 1) / 2)
            c.segment(p + gap * v + s * w, q - gap * v + s * w, color=colour, width=1.2)
    for (symbol, _, _), p in zip(atoms, place, strict=True):
        letter(c, p, symbol, size)
    if pairs:
        for i, a in lone:
            t = math.radians(a)
            pair(c, place[i] + 0.29 * np.array([math.cos(t), math.sin(t)]), a, LONE)
    return place


def band(c, p, q, r=0.2, colour=SHARED, k=0.82):
    """A pale band round the line from p to q: one group."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    a = math.atan2(*(q - p)[::-1])
    t1, t2 = np.linspace(a - math.pi / 2, a + math.pi / 2, 20), np.linspace(a + math.pi / 2, a + 1.5 * math.pi, 20)
    pts = [(q[0] + r * math.cos(t), q[1] + r * math.sin(t)) for t in t1] + [(p[0] + r * math.cos(t), p[1] + r * math.sin(t)) for t in t2]
    c.path(pts, closed=True, fill=tint(colour, k), color=None, layer=FILL)


def ringed(c, p, r=0.36, colour="#7C3AED"):
    """The ring that marks the atom at which the reader counts."""
    c.circle(p, r, color=colour, width=1.3)


def wedge(c, p, q, r=0.09, a=0.22, b=0.2):
    """A bond toward the reader, from the atom at p to the atom at q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n, s, e = np.array([-u[1], u[0]]), p + a * u, q - b * u
    c.path([s, e + r * n, e - r * n], closed=True, fill="ink", color=None)


def dashes(c, p, q, r=0.09, a=0.22, b=0.2, n=7):
    """A bond away from the reader."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    w, s, e = np.array([-u[1], u[0]]), p + a * u, q - b * u
    for t in np.linspace(0.1, 1, n):
        m = s + t * (e - s)
        c.segment(m - r * t * w, m + r * t * w, width=1.0)


def plain(c, p, q, a=0.22, b=0.2):
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    c.segment(p + a * u, q - b * u, width=1.2)


STEREO = {"left": 215, "up": 90, "wedge": -48, "dash": -8}    # the directions of a tetrahedron on paper, in degrees


def stereo(c, at, ends, bond=1.05, centre="C", directions=None, size=""):
    """A tetrahedron with two plain lines, a wedge and a row of dashes. ends has the symbols (up, left, wedge, dash)."""
    at, way = np.asarray(at, float), directions or STEREO
    out = []
    for kind, symbol in zip(("up", "left", "wedge", "dash"), ends, strict=True):
        t = math.radians(way[kind])
        q = at + bond * np.array([math.cos(t), math.sin(t)])
        long = {"b": 0.2 + 0.05 * (len(symbol) - 1)}
        {"wedge": wedge, "dash": dashes}.get(kind, plain)(c, at, q, **long)
        letter(c, q, symbol, size)
        out.append(q)
    letter(c, at, centre, size)
    return out


def cross(c, at, ends, bond=1.0, centre="C", colour="ink", size=""):
    """A flat cross with the symbols of its ends: up, right, down, left."""
    at = np.asarray(at, float)
    for symbol, u in zip(ends, ((0, 1), (1, 0), (0, -1), (-1, 0)), strict=True):
        u = np.array(u, float)
        c.segment(at + 0.22 * u, at + (bond - 0.22) * u, color=colour, width=1.2)
        letter(c, at + bond * u, symbol, size)
    letter(c, at, centre, size)


def strike(c, x, y, r, colour="#BE123C"):
    for s in (-1, 1):
        c.segment((x - r, y - s * r), (x + r, y + s * r), color=colour, width=2.0)


def tick(c, x, y, r=0.16, colour="#15803D"):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.75 * r), (x + r, y + 0.9 * r)], color=colour, width=2.0)


# ------------------------------------------------------------------------------------------ balloons
def balloon(c, d, view, colour, length=1.75, width=0.7, start=0.12, at3=None):
    """A balloon that is tied at a point, as a piece with its depth."""
    d = np.asarray(d, float) / np.linalg.norm(d)
    o = np.zeros(3) if at3 is None else np.asarray(at3, float)
    tip = models._place(o + start * d, **view)[0]
    mid, z, f = models._place(o + (length - width) * d, **view)
    r = view["scale"] * f * width

    def draw():
        edge = domains.outline(tip, mid, r)
        c.path(edge, closed=True, fill=tint(colour, 0.25), color=None)
        c.path(edge, closed=True, color="ink", width=0.8)
        c.circle(mid + r * np.array([-0.38, 0.42]), 0.2 * r, n=30, fill="white", color=None)

    return z, draw


def balloons(c, directions, turn=20.0, tilt=12.0, scale=0.8, at=(0.0, 0.0), **form):
    """Balloons of one size that are tied at one point."""
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    parts = [balloon(c, d, view, BALLOON[k % 4], **form) for k, d in enumerate(directions)]
    knot = models._place(np.zeros(3), **view)
    parts.append((knot[1], lambda: c.circle(knot[0], 0.07, n=24, fill="ink", color=None)))
    c.fixed = 1.0
    models._paint(parts)
    return view


# ------------------------------------------------------------------------------------------ the cube
CORNERS = [np.array(p, float) for p in ((1, 1, 1), (-1, 1, -1), (-1, -1, 1), (1, -1, -1))]     # no two share an edge
assert all(sum(p != q) == 2 for p, q in itertools.combinations(CORNERS, 2))
assert all(abs(math.degrees(math.acos(p @ q / 3)) - IDEAL) < 1e-9 for p, q in itertools.combinations(CORNERS, 2))


def cube(c, half, view, dots=True, body=False, colour=SHARED, middle=False):
    """A cube with half an edge `half`, its back edges dashed. dots marks the four corners, body draws the tetrahedron
    between them, middle a C in the middle with its four bonds. Gives a function from a corner to the page."""
    def put(p):
        return models._place(half * np.asarray(p, float), **view)[0]

    def depth(p):
        return models.view(half * np.asarray(p, float), view["turn"], view["tilt"])[2]

    every = [np.array(p, float) for p in itertools.product((-1, 1), repeat=3)]
    hidden = min(every, key=depth)
    parts = []
    for p, q in itertools.combinations(every, 2):
        if sum(p != q) == 1:
            back = any(np.array_equal(w, hidden) for w in (p, q))
            parts.append((depth((p + q) / 2) - (9 if back else 0), lambda p=p, q=q, back=back: c.segment(
                put(p), put(q), color="muted", width=0.8, dash="dashed" if back else "solid")))
    if body:
        for skip in range(4):
            face = [CORNERS[k] for k in range(4) if k != skip]
            z = depth(sum(face) / 3)
            if z > 0:
                parts.append((z - 3, lambda face=face, z=z: c.polygon(
                    [put(p) for p in face], fill=tint(colour, 0.9 - 0.25 * z / half), color=None)))
        for p, q in itertools.combinations(CORNERS, 2):
            parts.append((depth((p + q) / 2), lambda p=p, q=q: c.segment(put(p), put(q), color=colour, width=1.6)))
    if middle:
        for p in CORNERS:
            parts.append((depth(p / 2), lambda p=p: c.segment(put((0, 0, 0)), put(p), width=1.5)))
        parts.append((0.0, lambda: elements.atom(c, put((0, 0, 0)), "C", 0.26)))
    if dots:
        for p in CORNERS:
            parts.append((depth(p) + 5, lambda p=p: c.circle(put(p), 0.12, fill=colour, color="white", width=0.8)))
    models._paint(parts)
    return put


# ------------------------------------------------------------------------------------------ balls that touch
RADIUS = {"H": 1.10, "C": 1.70}             # angstroms, a rounded choice for the drawing, as in P1; the text prints no radius


def filled(c, places, symbols, turn, tilt, k, at=(0.0, 0.0), n=60):
    """A molecule as balls that cut into each other: discs from back to front, then the outlines that nothing hides."""
    balls = [(*models.view(p, turn, tilt)[[2, 0, 1]], s) for p, s in zip(places, symbols, strict=True)]
    x0, y0 = at
    discs = [(z + h, x, y, math.sqrt(RADIUS[s] ** 2 - h * h), s) for z, x, y, s in balls for h in np.linspace(0, RADIUS[s], n, endpoint=False)]
    for _, x, y, r, s in sorted(discs):
        c.circle((x0 + k * x, y0 + k * y), k * r, n=48, fill=elements.colour(s) if s != "C" else tint("#43474D", 0.1), color=None)
    ring = np.linspace(0, 2 * math.pi, 361)

    def seen(x, y, z, skip):
        return all(j in skip or RADIUS[s] ** 2 <= (x - u) ** 2 + (y - v) ** 2
                   or w + math.sqrt(RADIUS[s] ** 2 - (x - u) ** 2 - (y - v) ** 2) <= z + 1e-6 for j, (w, u, v, s) in enumerate(balls))

    def cut(pts, skip):
        run = []
        for x, y, z in [*pts, (0, 0, -99)]:
            if z > -90 and seen(x, y, z, skip):
                run.append((x0 + k * x, y0 + k * y))
            else:
                if len(run) > 1:
                    c.path(run, color="ink", width=0.7)
                run = []

    for i, (z, x, y, s) in enumerate(balls):
        cut([(x + RADIUS[s] * math.cos(a), y + RADIUS[s] * math.sin(a), z) for a in ring], {i})
    for i, j in itertools.combinations(range(len(balls)), 2):
        (zi, xi, yi, si), (zj, xj, yj, sj) = balls[i], balls[j]
        p, w = np.array([xi, yi, zi]), np.array([xj - xi, yj - yi, zj - zi])
        far = float(np.linalg.norm(w))
        along = (far ** 2 + RADIUS[si] ** 2 - RADIUS[sj] ** 2) / (2 * far)
        if along ** 2 >= RADIUS[si] ** 2:
            continue
        w /= far
        u = np.cross(w, [0.3, 0.8, 0.52])
        u /= np.linalg.norm(u)
        v, r, q = np.cross(w, u), math.sqrt(RADIUS[si] ** 2 - along ** 2), p + far * w
        ring3 = [p + along * w + r * (math.cos(a) * u + math.sin(a) * v) for a in ring]
        cut([tuple(g) if (g - p)[2] > 0 and (g - q)[2] > 0 else (0, 0, -99) for g in ring3], {i, j})


# The eight shapes of @exr:shp-match-eight: groups, lone pairs, middle, ends, places, turn, tilt, and a shift upward.
EIGHT = [(4, 0, "Si", "Cl", domains.directions(4)[0], 36, 12, -0.15), (2, 0, "C", "S", domains.directions(2)[0], 0, 0, 0.0),
         (4, 1, "P", "H", pyramid(ANGLE["PH3"], start=25), 0, 12, 0.1), (6, 0, "S", "F", domains.directions(6)[0], 28, 18, 0.0),
         (3, 1, "S", "O", bent(ANGLE["SO2"], 1), 0, 0, 0.1), (3, 0, "B", "F", domains.directions(3)[0], 0, 0, -0.15),
         (5, 0, "P", "F", domains.directions(5)[0], 12, 18, 0.0), (4, 2, "O", "F", bent(103), 0, 0, 0.1)]
