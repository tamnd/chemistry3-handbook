"""Shared by the figures of F7, Chapter 8: how molecules shake. The rows and the characters come from _f7_groups.py. The patterns come from
a small model with springs for the bonds, for the angles and for the way out of a plane. The stiffness of the springs is fitted by eye to
the measured places, so the lengths of the arrows are those of a model. The rows of the patterns are exact, and check() tests them.

    MODES["water"]          # a list of Mode: place (cm-1), row, arrows (one line of x, y, z for each atom)
    counted("C3v", AMMONIA) # everything the count gives: who stays, the numbers of the moves, all, travel, turn, vibrations
"""

import math
import re
from dataclasses import dataclass

import numpy as np
# Some of these names are only for the figures of the chapter, which take them from here.
from _f7 import RIGHT, TURN, WRONG, axis, colour, functions, group, mark, move, page, plane, row, tint  # noqa: F401
from _f7_01 import DARK, PAPER, cross, hook, polar  # noqa: F401
from _f7_05 import X, Y, Z, ammonia, matrix, spot3, square  # noqa: F401
from _f7_groups import CLASS, GROUP, HEAD, ROWS, STAY, XYZ, act, chars, fall, mirror, turn  # noqa: F401
from _f7_groups import TURN as TURNING

from chb.figlib import elements

MASS = {"H": 1.008, "C": 12.0, "N": 14.003, "O": 15.995, "F": 18.998, "B": 11.009}
STRETCH, BEND = "#0F766E", "#99D5CF"                                             # marks of stretches and of bends, dark and light
SHAKE = "#111827"                                                               # the arrows of a pattern
OUT = 1302.79                                                                   # cm-1 for the root of (mdyn/angstrom)/u


@dataclass
class Mode:
    place: float
    row: str
    arrows: np.ndarray


def ring(r, z, start=0, n=3):
    return [(r * math.cos(math.radians(start + 360 * k / n)), r * math.sin(math.radians(start + 360 * k / n)), z) for k in range(n)]


def bent(r, angle):
    a = math.radians(angle / 2)
    return [(0, 0, 0), (0, -r * math.sin(a), -r * math.cos(a)), (0, r * math.sin(a), -r * math.cos(a))]


def umbrella(r, angle):
    """Three atoms at the distance r with this angle between each two bonds. The first one lies over the axis x."""
    s = math.sqrt((1 - math.cos(math.radians(angle))) * 2 / 3)
    return [(0, 0, 0), *ring(r * s, -r * math.sqrt(1 - s * s))]


CUBE = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
WATER = bent(0.958, 104.48)
AMMONIA = umbrella(1.012, 106.67)
FLAT = [(0, 0, 0), *ring(1.307, 0)]
METHANE = [(0, 0, 0), *[tuple(1.087 / math.sqrt(3) * v for v in p) for p in CUBE]]
FORMALDEHYDE = [(0, 0, 0), (0, 0, 1.205), *bent(1.111, 116.13)[1:]]
ETHENE = [(0, 0, s * 0.6695) for s in (1, -1)] + [(0, t * 0.9289, s * 1.2321) for s in (1, -1) for t in (1, -1)]
SQUARE = [(0, 0, 0), (1.935, 0, 0), (0, 1.935, 0), (-1.935, 0, 0), (0, -1.935, 0)]
SIXFOLD = [(0, 0, 0)] + [tuple(1.561 * s * float(i == k) for i in range(3)) for k in range(3) for s in (1, -1)]
FIVE = [(0, 0, 0), *ring(1.522, 0), (0, 0, 1.564), (0, 0, -1.564)]

# name: group, symbols, places, bonds (i, j, stiffness), angles (i, middle, j, stiffness), planes (middle, three atoms, stiffness),
# and what two bonds, and two angles, feel of one another
MODEL = {
    "water": ("C2v", "OHH", WATER, [(0, k, 7.672) for k in (1, 2)], [(1, 0, 2, 0.645)], [], (-0.094, 0)),
    "ammonia": ("C3v", "NHHH", AMMONIA, [(0, k, 6.429) for k in (1, 2, 3)], [(i, 0, j, 0.551) for i, j in ((1, 2), (2, 3), (1, 3))], [], (-0.008, -0.081)),
    "bf3": ("D3h", "BFFF", FLAT, [(0, k, 6.592) for k in (1, 2, 3)], [(i, 0, j, 1.02) for i, j in ((1, 2), (2, 3), (1, 3))],
            [(0, (1, 2, 3), 0.288)], (1.117, 0)),
    "methane": ("Td", "CHHHH", METHANE, [(0, k, 4.896) for k in (1, 2, 3, 4)], [(i, 0, j, 0.525) for i in range(1, 5) for j in range(i + 1, 5)],
                [], (0.052, 0)),
    "formaldehyde": ("C2v", "COHH", FORMALDEHYDE, [(0, 1, 11.376), (0, 2, 4.274), (0, 3, 4.274)],
                     [(1, 0, 2, 0.663), (1, 0, 3, 0.663), (2, 0, 3, 0.34)], [(0, (1, 2, 3), 0.284)], (0, -0.146)),
}
# the measured places (cm-1) by row, from data/F7/fundamentals
MEASURED = {
    "water": {"A1": (3657, 1595), "B2": (3756,)},
    "ammonia": {"A1": (3337, 950), "E": (3444, 1627)},
    "bf3": {"A1'": (888,), "A2''": (691,), "E'": (1449, 480)},
    "methane": {"A1": (2917,), "E": (1534,), "T2": (3019, 1306)},
    "formaldehyde": {"A1": (2782, 1746, 1500), "B1": (1167,), "B2": (2843, 1249)},
}


def coordinates(p, bonds, angles, planes):
    """The lengths, the angles (times 1 angstrom) and the distances out of a plane."""
    p = p.reshape(-1, 3)
    out = [np.linalg.norm(p[i] - p[j]) for i, j, _ in bonds]
    for i, m, j, _ in angles:
        a, b = p[i] - p[m], p[j] - p[m]
        out.append(math.acos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
    for m, (i, j, k), _ in planes:
        n = np.cross(p[j] - p[i], p[k] - p[i])
        out.append(3 * (p[m] - p[i]) @ n / np.linalg.norm(n))
    return np.array(out)


def big(places, m):
    """The matrix of the move m for three arrows on each atom."""
    n = len(places)
    out = np.zeros((3 * n, 3 * n))
    for j, p in enumerate(places):
        q = act(m, p)
        i = min(range(n), key=lambda i: math.dist(q, places[i]))
        assert math.dist(q, places[i]) < 1e-3
        out[3 * i:3 * i + 3, 3 * j:3 * j + 3] = m
    return out


def shake(name):
    """The normal modes of the model, from the lowest place to the highest, each with its row."""
    g, symbols, places, bonds, angles, planes, (two, both) = MODEL[name]
    p, d = np.array(places, float).ravel(), 1e-5
    b = np.array([(coordinates(p + d * e, bonds, angles, planes) - coordinates(p - d * e, bonds, angles, planes)) / (2 * d) for e in np.eye(p.size)]).T
    k = np.diag([b_[-1] for b_ in (*bonds, *angles, *planes)])
    nb, na = len(bonds), len(angles)
    k[:nb, :nb] += two * (1 - np.eye(nb))
    k[nb:nb + na, nb:nb + na] += both * (1 - np.eye(na))
    m = np.repeat([MASS[s] for s in symbols], 3) ** -0.5
    force = m[:, None] * (b.T @ k @ b) * m[None, :]
    h, out = len(GROUP[g]), []
    every = {id(q): big(places, q) for c in CLASS[g] for q in c}
    for r, line in ROWS[g].items():
        proj = sum(line[0] * x / h * every[id(q)] for x, c in zip(line, CLASS[g], strict=True) for q in c)
        hold = big(places, mirror((0, 1, 0))) if line[0] == 2 and g != "Td" else np.eye(p.size)      # the first of a pair keeps under the mirror of x and z
        half = proj @ (np.eye(p.size) + hold) / 2
        values, vectors = np.linalg.eigh(half @ force @ half.T)
        for v, u in zip(values, vectors.T, strict=True):
            if v > 1e-6:
                one = (m * u).reshape(-1, 3)
                pairs = [one]
                if line[0] == 2 and g != "Td":                                       # the second of a pair: what a turn by 120 degrees adds
                    turned = every[id(next(q for c in CLASS[g] for q in c if abs(q[0][0] + 0.5) < 1e-3 and q[1][0] > 0 and q[2][2] > 0))] @ one.ravel()
                    pairs.append(((turned + 0.5 * one.ravel()) * 2 / math.sqrt(3)).reshape(-1, 3))
                out += [Mode(OUT * math.sqrt(v), r, w / np.linalg.norm(w, axis=1).max()) for w in pairs]
    return sorted(out, key=lambda o: o.place)


MODES = {n: shake(n) for n in MODEL}


def counted(g, places, straight=False):
    """The whole count of one molecule: the atoms that stay, the numbers of the moves and the rows at each step."""
    stay, times = chars(g, STAY(places)), chars(g, XYZ)
    whole = [a * b for a, b in zip(stay, times, strict=True)]
    turn = chars(g, TURNING)
    rest = [a - b - c for a, b, c in zip(whole, times, turn, strict=True)]
    for c, value in zip(CLASS[g], whole, strict=True):
        assert abs(np.trace(big(places, c[0])) - value) < 1e-3                         # the second way: the full matrix
    return {"stay": stay, "times": times, "all": whole, "turn": turn, "vib": rest, "rows": [fall(g, x) for x in (whole, times, turn, rest)]}


def stay_on(g, ends):
    """The characters of one arrow on each bond from the middle to these ends."""
    return chars(g, STAY(ends))


def rows(d):
    """A sum of rows for a label: 2A1 + B2."""
    return " + ".join((str(n) if n > 1 else "") + row(r) for r, n in d.items()) or "0"


def whole(v):
    """A character as a label."""
    return str(round(v) + 0)


LOOK = {"side": lambda p: p, "top": lambda p: (p[2], p[0], p[1])}                # the axis z upward, or toward the reader with x to the right
SIZE = {"H": 0.2, "C": 0.27, "N": 0.27, "O": 0.27, "F": 0.25, "B": 0.27, "S": 0.29, "Xe": 0.32}
SHOWN = 0.27                                                                    # cm: a step that is shorter than this is drawn this long


def formula(name):
    """H2O as TeX with small numbers."""
    return r"\mathrm{" + re.sub(r"(\d+)", r"_{\1}", name) + "}"


def from_edge(a, b, r):
    """The arrow from a to b, moved along itself so that it begins at the edge of a ball of the radius r."""
    d = math.dist(a, b) or 1
    s = (r * (b[0] - a[0]) / d, r * (b[1] - a[1]) / d)
    return (a[0] + s[0], a[1] + s[1]), (b[0] + s[0], b[1] + s[1])


def dot_or_cross(c, p, toward, r=0.13, color=SHAKE):
    """An arrow along the look: a dot in a ring comes toward the reader, a cross in a ring goes away."""
    c.circle(p, r, color=color, fill="white", width=1.0)
    if toward:
        c.circle(p, 0.045, color=None, fill=color)
    else:
        s = r / math.sqrt(2)
        for k in (1, -1):
            c.segment((p[0] - s, p[1] - k * s), (p[0] + s, p[1] + k * s), color=color, width=1.0)


def ball_and_stick(c, v, symbols, places, sticks, arrows=None, step=0.8, look="side", size=1.0, ring=(), color=SHAKE, more=(), names=(), faint=False, width=1.6):
    """A molecule in the view v = (turn, tilt, scale, at) of spot3, with the arrows of a pattern. An arrow begins at the edge of its atom. step is
    the length in cm of an arrow of length 1. ring has the numbers of the atoms that stay, and names the words beside the atoms. Gives the
    places on the page."""
    way, parts = LOOK[look], list(more)
    at = [spot3(way(p), v) for p in places]
    r = [SIZE[s] * size for s in symbols]
    for i, j in sticks:
        parts.append((min(at[i][1], at[j][1]) - 0.01, lambda i=i, j=j: c.segment(at[i][0], at[j][0], width=1.3, color="light" if faint else "ink")))
    for i, s in enumerate(symbols):
        parts.append((at[i][1], lambda i=i, s=s: elements.atom(c, at[i][0], s, r[i])))
        if i in ring:
            parts.append((at[i][1] + 0.01, lambda i=i: c.circle(at[i][0], r[i] + 0.08, color=RIGHT, width=1.8)))
    for i, u in enumerate(arrows if arrows is not None else ()):
        (x, y), z = at[i]
        (a, b), w = spot3(way(np.asarray(places[i]) + np.asarray(u)), v)
        dx, dy, long = a - x, b - y, math.hypot(a - x, b - y)
        whole_step = float(np.linalg.norm(u))
        if whole_step < 0.03:
            continue
        if long < 0.12 * v[2] * whole_step:                                       # along the look
            side = (x + r[i] + 0.17, y + r[i] * 0.6)
            parts.append((99, lambda side=side, toward=w > z: dot_or_cross(c, side, toward, color=color)))
            continue
        e = (dx / long, dy / long)
        show = max(step * long / v[2], SHOWN)
        begin = (x + r[i] * e[0], y + r[i] * e[1])
        parts.append((max(z, w) + 0.02, lambda begin=begin, e=e, show=show: c.arrow(begin, (begin[0] + show * e[0], begin[1] + show * e[1]), color=color, width=width)))
    for i, word in enumerate(names):
        if word:
            d = np.array(at[i][0]) - np.array(at[0][0]) if i else np.array((0.0, 1.0))
            d = d / (np.linalg.norm(d) or 1)
            parts.append((99, lambda i=i, d=d, word=word: c.text((at[i][0][0] + (r[i] + 0.22) * d[0], at[i][0][1] + (r[i] + 0.22) * d[1]), word, size="small", color="mutedtext")))
    for _, draw in sorted(parts, key=lambda part: part[0]):
        draw()
    return [p for p, _ in at]


FLATVIEW = {"water": "side", "ammonia": "top", "bf3": "top", "formaldehyde": "side", "methane": "side"}


def pattern(c, name, k, at, scale=1.0, step=0.8, turn=0.0, tilt=0.0, look=None, arrows=None, **kw):
    """The pattern number k of a molecule, counted from the lowest place."""
    _, symbols, places, sticks, *_ = MODEL[name]
    u = MODES[name][k].arrows if arrows is None else arrows
    return ball_and_stick(c, (turn, tilt, scale, at), symbols, places, [b[:2] for b in sticks], u, step, look or FLATVIEW[name], **kw)


def around_middle(name, way):
    """The small steps of all atoms when the molecule turns about an axis through the middle of its mass, the longest one 1."""
    _, symbols, places, *_ = MODEL[name]
    m, p = np.array([MASS[s] for s in symbols]), np.array(places, float)
    u = np.cross(way, p - m @ p / m.sum())
    return u / np.linalg.norm(u, axis=1).max()


def in_model(way):
    """An arrow (x, y, z) of this volume in the axes of chb.figlib.models, where x goes to the right and z to the reader."""
    return way[1], way[2], way[0]


def ruler(c, lo, hi, x0, x1, y, step, first=None):
    """A ruler for places of bands. Gives the function from a place to its x on the page."""
    def x(v):
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)
    c.segment((x0, y), (x1, y), width=1.1)
    v = first or lo
    while v <= hi:
        c.segment((x(v), y), (x(v), y - 0.12), width=0.9)
        c.label((x(v), y - 0.36), str(v), pos="center", size="small", color="mutedtext")
        v += step
    return x


def band(c, x, y, kind, height=0.9, wide=0.14):
    """The mark of a measured band over a ruler: dark for a stretch, light with an edge for a bend."""
    square(c, (x - wide / 2, y), (x + wide / 2, y + height), color=STRETCH, fill=STRETCH if kind == "stretch" else BEND, width=0.9)


def small_table(c, x, y, g, w=0.8, h=0.5, first=0.85, size="small", last=1.95):
    """The table of a group with x, y, z and the turns only. Gives the right and the lower edge."""
    rows_, words = list(ROWS[g]), functions(g)
    right, low = x + first + w * len(HEAD[g]) + last, y - h * (len(rows_) + 1)
    for q, thick in ((y, 1.0), (y - h, 0.7), (low, 1.0)):
        c.segment((x, q), (right, q), width=thick)
    c.label((x + first / 2, y - h / 2), group(g), pos="center", size=size)
    for q in (x + first, x + first + w * len(HEAD[g])):
        c.segment((q, y), (q, low), color="muted", width=0.5)
    for k, (many, name) in enumerate(HEAD[g]):
        c.label((x + first + (k + 0.5) * w, y - h / 2), move(name, many), pos="center", color=colour(name), size=size)
    for j, r in enumerate(rows_):
        q = y - (j + 1.5) * h
        c.label((x + first / 2, q), row(r), pos="center", size=size)
        for k, value in enumerate(ROWS[g][r]):
            c.label((x + first + (k + 0.5) * w, q), str(value), pos="center", size=size)
        if words[r][0]:
            c.label((x + first + w * len(HEAD[g]) + 0.1, q), words[r][0], pos="right", gap=0, size=size)
    return right, low


def check():
    """Every pattern has the row that the count gives, lies within 5 percent of its measured band, and carries nothing away."""
    for name, modes in MODES.items():
        g, symbols, places, *_ = MODEL[name]
        assert {r: len([m for m in modes if m.row == r]) // ROWS[g][r][0] for r in {m.row for m in modes}} == counted(g, places)["rows"][3]
        for r, bands in MEASURED[name].items():
            have = sorted((m.place for m in modes if m.row == r), reverse=True)[::ROWS[g][r][0]]
            assert all(abs(a / b - 1) < 0.05 for a, b in zip(have, bands, strict=True)), (name, r, have)
        for m in modes:
            weight = np.array([MASS[s] for s in symbols])[:, None]
            assert np.abs((weight * m.arrows).sum(0)).max() < 2e-2                     # the middle of the mass stays
            assert np.abs((weight * np.cross(np.array(places), m.arrows)).sum(0)).max() < 2e-2      # and nothing turns


check()
