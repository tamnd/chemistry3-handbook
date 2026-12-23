"""Shared by the figures of I1, Chapter 8: heats of group 14, balls in space, and tetrahedra seen from above.

Every heat comes from the data set group-14 (data/I1/group-14). `say` stops the drawing when a printed number is not the
computed one.
"""

import importlib.util
import itertools
import math
import os
import random
import re

import numpy as np
from chb.figlib import elements as el
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, "..", "..", "data", "I1", name, "fetch.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_data = _load("group-14")
HEAT, ENTROPY, NUMBER = _data.heats(), _data.entropies(), _data.numbers()       # kJ/mol, J/(mol K), by name
UP, DOWN = el.role("heat in"), el.role("heat out")
MARK, WRONG, GOOD = "#0F6868", "#BE123C", "#0F6868"
STICK = "#6B7280"
FACE = "#F3E3B3"                                       # the ground colour of a tetrahedron around silicon
OXYGEN = el.colour("O")
R3 = math.sqrt(3)


def ce(formula):
    """A formula as TeX math, for the figures have no mhchem: ce("SiO4^4-"), ce("E=O"), ce("NaAlSi2O6.H2O")."""
    body, _, charge = formula.partition("^")
    body = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", body)
    for sign, tex in (("-", "{-}"), ("=", "{=}"), (".", r"\cdot ")):
        body = body.replace(sign, tex)
    return rf"\mathrm{{{body}}}" + (f"^{{{charge}}}" if charge else "")


def surveys():
    """The surveys of the data set blood-lead: (first year, last year, median, 95th percentile)."""
    return _load("blood-lead").read()


def blood(c, f, dots=0.075, dark="ink", pale=DOWN):
    """Both curves of the surveys, broken where more than three years lie between two surveys. Gives back the points."""
    rows = [((a + b) / 2, m, h) for a, b, m, h in surveys()]
    gaps = 0
    for col, colour, width in ((2, tint(pale, 0.35), 1.6), (1, dark, 2.0)):
        for p, q in zip(rows, rows[1:], strict=False):
            far = q[0] - p[0] > 3
            gaps += far
            c.segment(f(p[0], p[col]), f(q[0], q[col]), color=colour, width=width, dash="dashed" if far else "solid")
        for r in rows:
            c.circle(f(r[0], r[col]), dots, fill=colour, width=0.4)
    assert gaps == 4 or gaps == 6, gaps
    return rows


def say(value, printed, digits=0, slack=None):
    """The printed number as TeX. It must be the rounded one."""
    slack = 0.51 * 10 ** -digits if slack is None else slack
    assert abs(value - printed) <= slack, (value, printed)
    return f"{printed:.{digits}f}"


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def box(c, x0, y0, x1, y1, fill="#F4F6F8", color="muted", width=0.6):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=fill, color=color, width=width)


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def cross(c, x0, y0, x1, y1, width=2.6):
    """Two lines over a wrong picture."""
    for a, b in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))):
        c.segment(a, b, color=WRONG, width=width)


def step(c, x, y0, y1, words="", pos="right", width=1.9, at=0.5, gap=4, color=None, size="footnotesize"):
    """An arrow from one height to the next, blue when energy goes in and brown when it comes out. The words are TeX."""
    color = color or (UP if y1 > y0 else DOWN)
    c.arrow((x, y0), (x, y1), color=color, width=width)
    if words:
        c.label((x, y0 + at * (y1 - y0)), words, pos=pos, gap=gap, color=color, size=size)


# --------------------------------------------------------------------------------------------------- balls in space
def seen(p, turn=24, tilt=17):
    """A point in space on the page: (right, up, toward the reader)."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = p
    u, w = x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)
    return np.array([u, y * math.cos(b) - w * math.sin(b), y * math.sin(b) + w * math.cos(b)])


def model(c, at, k, atoms, bonds=(), turn=24, tilt=17, stick=1.8, show="none", colours=None, fade=0.0, size="scriptsize"):
    """Balls [(place, symbol, radius in cm)] and sticks [(i, j)] or [(i, j, colour, width)] around the point `at`, from back to
    front. k is the length of one unit in cm. fade > 0 makes the balls at the back paler."""
    q = [seen(p, turn, tilt) for p, _, _ in atoms]
    zs = [v[2] for v in q] or [0]
    low, high = min(zs), max(zs)
    parts = [(v[2], 1, i) for i, v in enumerate(q)]
    parts += [((q[b[0]][2] + q[b[1]][2]) / 2 - 1e-6, 0, b) for b in bonds]
    for _, what, d in sorted(parts, key=lambda t: t[:2]):
        if what == 0:
            i, j, colour, width = (*d, STICK, stick) if len(d) == 2 else d
            a, b = np.array(at) + k * q[i][:2], np.array(at) + k * q[j][:2]
            c.segment(a, b, color=colour, width=width)
        else:
            p, s, r = atoms[d]
            place = np.array(at) + k * q[d][:2]
            far = fade * (high - q[d][2]) / (high - low) if high > low else 0
            if colours and d in colours:
                c.circle(place, r, fill=tint(colours[d], far), color="ink", width=0.5)
            elif far > 0.02 or show == "none":
                c.circle(place, r, fill=tint(el.colour(s), far), color="ink", width=0.5)
            else:
                el.atom(c, place, s, r=r, show=show, size=size)
    return q


def near(points, limit):
    """All pairs of points that are not farther apart than `limit`."""
    p = np.array(points, float)
    d = np.linalg.norm(p[:, None] - p[None], axis=2)
    return [(i, j) for i in range(len(p)) for j in range(i + 1, len(p)) if d[i, j] <= limit]


def triatomic(c, x, y, s="C", turn=0.0, r=0.2, arm=0.55, show="mark"):
    """A molecule O=E=O around (x, y)."""
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for q in (-1, 1):
        for d in (-0.05, 0.05):
            c.segment((x - d * v, y + d * u), (x + q * arm * u - d * v, y + q * arm * v + d * u), width=1.0, color="#6B7280")
    for q in (-1, 1):
        el.atom(c, (x + q * arm * u, y + q * arm * v), "O", r=r, show=show)
    el.atom(c, (x, y), s, r=r * 1.15, show="none")


def net(c, x, y, nx, ny, s, middle="Si", r=0.2, seed=3, shake=0.05, tails=True, ghost=False):
    """A frame drawn flat: a middle atom at each point of a grid with its lower left corner at (x, y), oxygen on each bond."""
    rng = random.Random(seed)
    at = {(i, j): (x + s * i + rng.uniform(-shake, shake), y + s * j + rng.uniform(-shake, shake)) for i in range(nx) for j in range(ny)}
    ends = []
    for (i, j), p in at.items():
        for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            q = at.get((i + di, j + dj))
            if q is None and tails:
                q = (p[0] + 0.62 * s * di, p[1] + 0.62 * s * dj)
                c.segment(p, q, color="#6B7280", width=1.4)
                ends.append((p[0] + 0.5 * s * di, p[1] + 0.5 * s * dj))
            elif q is not None and (di, dj) in ((1, 0), (0, 1)):
                c.segment(p, q, color="#6B7280", width=1.4)
                ends.append(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2))
    for p in ends:
        el.atom(c, p, "O", r=0.62 * r, show="none")
    for p in at.values():
        if ghost:
            c.circle(p, r, fill=tint(el.colour(middle), 0.5), color="ink", width=0.6, dash="dashed")
        else:
            el.atom(c, p, middle, r=r, show="none")
    return at


def cage():
    """The 60 atoms of the cage in pm, with 146 on the rings of five and 140 between the rings of six, and those rings of five."""
    g = (1 + math.sqrt(5)) / 2
    v = [np.array(q, float) for a, b in itertools.product((-1, 1), repeat=2) for q in ((0, a, b * g), (a, b * g, 0), (b * g, 0, a))]
    edge = 140 + 2 * 146
    v = [p * edge / 2 for p in v]
    atoms, fives = [], []
    for p in v:
        ring = []
        for q in v:
            if 0 < np.linalg.norm(p - q) < edge * 1.01:
                ring.append(len(atoms))
                atoms.append(p + (q - p) * 146 / edge)
        fives.append(ring)
    assert len(atoms) == 60 and all(len(r) == 5 for r in fives)
    return atoms, fives


# ------------------------------------------------------------------------------------ tetrahedra, seen from above
def tri(c, at, angle, s=1.0, fill=FACE, dot=True, dots=0.075, corners=0.0, color="ink", width=0.9):
    """One tetrahedron from above: a triangle with the side s, one corner at `angle` degrees from its middle `at`. The dot
    is the corner that points to the reader. corners > 0 draws the three oxygen atoms of the ground."""
    r = s / R3
    pts = [(at[0] + r * math.cos(math.radians(angle + a)), at[1] + r * math.sin(math.radians(angle + a))) for a in (0, 120, 240)]
    c.polygon(pts, fill=fill, color=color, width=width)
    if corners:
        for p in pts:
            c.circle(p, corners, fill=OXYGEN, color="ink", width=0.4)
    if dot:
        c.circle(at, dots, fill=OXYGEN, color="ink", width=0.4)
    return pts


def ring(n, at=(0, 0), s=1.0, turn=90.0):
    """The middles and angles of n tetrahedra in a ring, each with one free corner that points outward."""
    r = s / R3
    d = r / 2 + r * R3 / 2 / math.tan(math.pi / n)
    return [((at[0] + d * math.cos(math.radians(turn + 360 * i / n)), at[1] + d * math.sin(math.radians(turn + 360 * i / n))),
             turn + 360 * i / n) for i in range(n)]


def chain(n, at=(0, 0), s=1.0, first_up=True):
    """n tetrahedra in a straight chain that starts at the corner `at`: free corners up and down in turn."""
    h = s / (2 * R3)                                     # from the ground line of a triangle to its middle
    out = []
    for i in range(n):
        up = (i % 2 == 0) == first_up
        out.append(((at[0] + (i + 0.5) * s, at[1] + (h if up else -h)), 90 if up else -90))
    return out


def double(n, at=(0, 0), s=1.0):
    """Two chains that share corners across, n tetrahedra in each. n is even and the shared corners are the upper ones."""
    return chain(n, at, s, True) + chain(n, (at[0], at[1] + s * R3), s, False)


def sheet(n, rows, at=(0, 0), s=1.0):
    """A sheet of `rows` chains with n tetrahedra in each, every one of them with three shared corners inside the sheet."""
    out = []
    for j in range(rows):
        out += chain(n, (at[0], at[1] + j * s * R3), s, j % 2 == 0)
    return out


def shared(tris, s=1.0):
    """How many corners each tetrahedron of a list shares inside the list."""
    r = s / R3
    pts = [[(m[0] + r * math.cos(math.radians(a + t)), m[1] + r * math.sin(math.radians(a + t))) for t in (0, 120, 240)] for m, a in tris]
    count = []
    for i, own in enumerate(pts):
        others = [q for j, two in enumerate(pts) if j != i for q in two]
        count.append(sum(any(math.dist(p, q) < 1e-6 * s + 1e-9 for q in others) for p in own))
    return count


assert shared(ring(3)) == [2] * 3 and shared(ring(4)) == [2] * 4 and shared(ring(6)) == [2] * 6
assert shared(chain(6)) == [1, 2, 2, 2, 2, 1]
assert sorted(shared(double(4))) == [1, 1, 2, 2, 2, 2, 3, 3]


# ------------------------------------------------------------------------------------------------------- quartz
def quartz(cells=(2, 2, 2)):
    """The atoms of a block of quartz, [(place in pm, symbol)]. The cell is the measured one, a = 491.35 and c = 540.50 pm.
    The places in the cell are proved by what they give: four oxygen atoms around each silicon atom near 161 pm."""
    a, h = 491.35, 540.50
    u, (x, y, z) = 0.4697, (0.4133, 0.2672, 0.7855)
    third = 1 / 3
    si = [(u, 0, 2 * third), (0, u, third), (-u, -u, 0)]
    ox = [(x, y, z), (-y, x - y, z + 2 * third), (y - x, -x, z + third), (y, x, -z), (x - y, -y, third - z), (-x, y - x, 2 * third - z)]
    out = []
    for i in range(cells[0]):
        for j in range(cells[1]):
            for m in range(cells[2]):
                for s, places in (("Si", si), ("O", ox)):
                    for p in places:
                        f = [p[0] % 1 + i, p[1] % 1 + j, p[2] % 1 + m]
                        out.append((np.array([a * (f[0] - f[1] / 2), h * f[2], a * f[1] * R3 / 2]), s))
    return out


def _prove_quartz():
    atoms = quartz((3, 3, 3))
    middle = np.mean([p for p, _ in atoms], axis=0)
    si = min((p for p, s in atoms if s == "Si"), key=lambda p: np.linalg.norm(p - middle))
    d = sorted(np.linalg.norm(p - si) for p, s in atoms if s == "O")
    assert all(157 < v < 165 for v in d[:4]) and d[4] > 300, d[:5]


_prove_quartz()
