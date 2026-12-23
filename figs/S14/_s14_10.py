"""Shared by the figures of S14, Chapter 10: glasses, blocks of ice, molecules of water flat on the page, the dotted line of a
hydrogen bond, the net of ice from its measured places, and the numbers of the text.

A unit is a centimetre on the page and an angstrom in space. The dotted line is the sign of Chapter 9 for the force between two
molecules, and here each one starts at an H and ends at an O, N or F.
"""

import csv
import math
import os

import numpy as np
from _s14 import LONE, MARK, SHARED
from _s14_06 import built, flat
from _s14_09 import BAD, BOIL, COLD, F, GOOD, HOT, ROOT, celsius, deg, hold

from chb.figlib import BACK, FILL, models, tint
from chb.figlib import chem as ch

ICE, WET, OIL, WAX, WOOD = "#5FA8C9", "#1D4ED8", "#D9A514", "#C9A64B", "#B08A57"
WATER_FILL, ICE_FILL = tint(WET, 0.86), tint(ICE, 0.55)


# ------------------------------------------------------------------------------------------ the families
# One row of the table for each step; the names are those of data/P1/rossini-1952.
FAMILY = {14: ("methane", "silane", "germane", "stannane"), 15: ("ammonia", "phosphane", "arsane", "stibane"),
          16: ("water", "hydrogen sulfide", "hydrogen selenide", "hydrogen telluride"),
          17: ("hydrogen fluoride", "hydrogen chloride", "hydrogen bromide", "hydrogen iodide")}
FORMULA = {14: ("CH$_4$", "SiH$_4$", "GeH$_4$", "SnH$_4$"), 15: ("NH$_3$", "PH$_3$", "AsH$_3$", "SbH$_3$"),
           16: ("H$_2$O", "H$_2$S", "H$_2$Se", "H$_2$Te"), 17: ("HF", "HCl", "HBr", "HI")}
TINT = {14: "#4B5563", 15: "#1D4ED8", 16: "#BE123C", 17: "#15803D"}


def line(group):
    """The straight line through the boiling points of rows 3, 4 and 5: a function of the row."""
    t = [celsius(n) for n in FAMILY[group][1:]]
    slope = (t[2] - t[0]) / 2
    return lambda row: sum(t) / 3 + slope * (row - 4)


GAP = {g: celsius(FAMILY[g][0]) - line(g)(2) for g in FAMILY}
assert [round(GAP[g]) for g in (14, 15, 16, 17)] == [-18, 93, 193, 132] and round(line(16)(2)) == -93

# The price of one dotted line: ice to gas at 0 degrees Celsius is 51.06 kJ for a mole, two lines for each molecule.
SUBLIME, MELT = 51.06, 6.01
LINE = SUBLIME / 2 / F
assert round(LINE, 2) == 0.26 and round(100 * MELT / SUBLIME) == 12
RHO_ICE, RHO_0, RHO_SEA = 916.7, 999.84, 1027.0


# ------------------------------------------------------------------------------------------ glasses and blocks
def glass(c, x, y, half, high, level=None, fill=None, foot=None, width=1.5, edge="ink"):
    """A glass or a cup from the side, open at the top, its foot at the height y. foot is half the width at the foot."""
    foot = half if foot is None else foot
    at = lambda h: foot + (half - foot) * h / high  # noqa: E731
    if level:
        c.polygon([(x - foot, y), (x + foot, y), (x + at(level), y + level), (x - at(level), y + level)], color=None, fill=fill or WATER_FILL, layer=BACK)
        c.segment((x - at(level), y + level), (x + at(level), y + level), color=WET if fill is None else "muted", width=0.9, layer=FILL)
    c.path([(x - half, y + high), (x - foot, y), (x + foot, y), (x + half, y + high)], color=edge, width=width)


def rounded(w, h, r, x=0.0, y=0.0, turn=0.0, n=6):
    """The edge of a block w by h with round corners, turned by some degrees, with its middle at (x, y)."""
    a, out = math.radians(turn), []
    for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(n + 1):
            t = math.radians(90 * k + 90 * j / n)
            u, v = sx * (w / 2 - r) + r * math.cos(t), sy * (h / 2 - r) + r * math.sin(t)
            out.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    return out


def block(c, x, y, w, h=None, turn=0.0, r=0.12, fill=None, edge=ICE, white=False, shine=True, seed=4):
    """A block of ice from the side. white fills its middle with tiny bubbles."""
    h = h or w
    c.path(rounded(w, h, r, x, y, turn), closed=True, fill=fill or ICE_FILL, color=edge, width=1.2)
    a = math.radians(turn)
    put = lambda u, v: (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a))  # noqa: E731
    if shine:
        c.segment(put(-0.36 * w, 0.02 * h), put(-0.14 * w, 0.32 * h), color="white", width=1.8)
        c.segment(put(-0.36 * w, -0.2 * h), put(0.02 * w, 0.32 * h), color="white", width=1.0)
    if white:
        rng = np.random.default_rng(seed)
        for _ in range(70):
            u, v = rng.normal(0.03, 0.12, 2)
            if abs(u) < 0.32 and abs(v) < 0.32:
                c.circle(put(u * w, v * h), float(rng.uniform(0.03, 0.055)), n=16, fill="white", color=ICE, width=0.4)


# ------------------------------------------------------------------------------------------ molecules flat on the page
HALF = 104.5 / 2


def step(p, degrees, r):
    return p[0] + r * math.cos(math.radians(degrees)), p[1] + r * math.sin(math.radians(degrees))


def water(c, p, turn, r=0.3, long=0.62, show="symbol", ends=(-HALF, HALF), width=2.4, h=0.66):
    """A molecule of water: O at p, its two H on both sides of the direction `turn`. Gives the two places of H."""
    out = [step(p, turn + e, long) for e in ends]
    for q in out:
        c.segment(p, q, width=width)
    for q in out:
        ch.atom(c, q, "H", r=h * r, show=show)
    ch.atom(c, p, "O", r=r, show=show)
    return out


def dots(c, p, q, a=0.0, b=0.0, r=0.04, gap=0.15, colour=MARK):
    """The dotted line of a hydrogen bond from p to q. a and b are the radii of the atoms that it does not touch."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    hold(c, p + (a + 0.09) * u if a else p, q - (b + 0.09) * u if b else q, r=r, step=gap, colour=colour)


def drop(c, p, degrees, long=0.75, wide=0.24, layer=None, tone=0.3):
    """A lone pair as an orange drop, with its thin end at p."""
    a = math.radians(degrees)
    pts = []
    for k in range(41):
        t = math.pi * (2 * k / 40 - 1)
        u, v = long * (1 + math.cos(t)) / 2, wide * math.sin(t) * (1 + math.cos(t)) / 2 * 1.35
        pts.append((p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)))
    c.path(pts, closed=True, fill=tint(LONE, tone), color=LONE, width=0.9, **({"layer": layer} if layer is not None else {}))
    mid = step(p, degrees, 0.68 * long)
    for s in (1, -1):
        c.circle((mid[0] - s * 0.075 * math.sin(a), mid[1] + s * 0.075 * math.cos(a)), 0.045, fill=LONE, color=LONE, width=0.3)


def cross(c, p, r=0.3):
    for s in (1, -1):
        c.segment((p[0] - r, p[1] - s * r), (p[0] + r, p[1] + s * r), color=BAD, width=2.6)


# Lewis pictures with places by hand, in bonds: atoms, bonds, and the lone pairs as (atom, direction). r90 turns one.
FLAT = {
    "water": ([("O", 0, 0), ("H", 0.79, -0.61), ("H", -0.79, -0.61)], [(0, 1, 1), (0, 2, 1)], [(0, 55), (0, 125)]),
    "ammonia": ([("N", 0, 0), ("H", 0, -1), ("H", -0.92, 0.38), ("H", 0.92, 0.38)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], [(0, 90)]),
    "fluoride": ([("F", 0, 0), ("H", 1, 0)], [(0, 1, 1)], [(0, 90), (0, 180), (0, 270)]),
    "methane": ([("C", 0, 0), ("H", 1, 0), ("H", 0, 1), ("H", -1, 0), ("H", 0, -1)], [(0, k, 1) for k in range(1, 5)], []),
    "methanol": ([("C", 0, 0), ("H", 0, 1), ("H", -1, 0), ("H", 0, -1), ("O", 1, 0), ("H", 1.6, 0.8)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (4, 5, 1)], [(4, -90), (4, -18)]),
    "ether": ([("C", -1, 0), ("O", 0, 0), ("C", 1, 0), ("H", -2, 0), ("H", -1, 1), ("H", -1, -1), ("H", 2, 0), ("H", 1, 1), ("H", 1, -1)],
              [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (2, 6, 1), (2, 7, 1), (2, 8, 1)], [(1, 90), (1, 270)]),
    "ethanol": ([("C", -1, 0), ("C", 0, 0), ("O", 1, 0), ("H", 1.6, 0.8), ("H", -2, 0), ("H", -1, 1), ("H", -1, -1), ("H", 0, 1), ("H", 0, -1)],
                [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1), (1, 7, 1), (1, 8, 1)], [(2, -90), (2, -18)]),
}


def turned(name, turn=0.0, mirror=False):
    """A Lewis picture of FLAT, turned by some degrees, and before that mirrored left to right."""
    atoms, bonds, lone = FLAT[name]
    s, a = -1 if mirror else 1, math.radians(turn)
    return ([(k, s * x * math.cos(a) - y * math.sin(a), s * x * math.sin(a) + y * math.cos(a)) for k, x, y in atoms], bonds,
            [(i, (180 - t if mirror else t) + turn) for i, t in lone])


def draw(c, name, at, turn=0.0, mirror=False, bond=0.95, **kw):
    """One molecule of FLAT in letters. Gives the places of its atoms."""
    return flat(c, at, *turned(name, turn, mirror), bond=bond, **kw)


def five_pairs(c, lines=False):
    """The five pairs of the problem, 13.46 cm by 8.4 cm. lines=True draws the dotted lines, or a cross where there is none."""
    b, top = 0.7, 270 - 217.65                     # a molecule of water with one H straight down
    for k, letter in enumerate("ABCDE"):
        x0, y0 = (0.15 + 4.42 * k, 4.25) if k < 3 else (2.36 + 4.42 * (k - 3), 0.1)
        c.rounded_rect(x0, y0, x0 + 4.3, y0 + 4.0, 0.12, color="muted", width=0.8)
        c.text((x0 + 0.35, y0 + 3.65), letter)
        x, low, high = x0 + 2.15, y0 + 0.95, y0 + 3.0
        if letter == "E":
            p = draw(c, "fluoride", (x0 + 0.75, y0 + 1.95), bond=b)
            q = draw(c, "fluoride", (x0 + 2.95, y0 + 1.95), bond=b)
            a, z, words = p[1], q[0] - (0.35, 0), ("HF", "HF")
        elif letter == "B":
            p, q = draw(c, "ether", (x, low), bond=b), draw(c, "ether", (x, high), bond=b)
            a = z = None
        else:
            q = draw(c, {"A": "ammonia", "C": "ether", "D": "methane"}[letter], (x, low), bond=b)
            p = draw(c, "water", (x, high), turn=top, bond=b)
            i = min((1, 2), key=lambda j: p[j][1])
            a, z = p[i], None if letter == "D" else np.array(q[1 if letter == "C" else 0]) + (0, 0.36)
        if not lines:
            continue
        if a is not None and z is not None:
            u = (z - a) / np.linalg.norm(z - a)
            dots(c, a + 0.24 * u, z, r=0.055, gap=0.16)
        else:
            c.text((x + (0 if letter == "B" else 1.1), (low + high) / 2), "no line", size="footnotesize", color=BAD)


# ------------------------------------------------------------------------------------------ five molecules in space
UP = [np.array(p, float) / math.sqrt(3) for p in ((1, 1, 1), (-1, 1, -1), (-1, -1, 1), (1, -1, -1))]


def five(oo=2.76, oh=0.96):
    """A molecule of ice and its four neighbours: [(O, H, H)], the middle one first. It gives two H and takes two. Each angle
    is that of a tetrahedron."""
    out = [(np.zeros(3), oh * UP[0], oh * UP[1])]
    for k, u in enumerate(UP):
        o = oo * u
        w = np.cross(u, UP[(k + 1) % 4])
        w /= np.linalg.norm(w)
        v = np.cross(u, w)
        three = [u / 3 + math.sqrt(8) / 3 * (math.cos(t) * w + math.sin(t) * v) for t in np.radians([20 + 40 * k, 140 + 40 * k])]
        out.append((o, o + oh * three[0], o + oh * three[1]) if k < 2 else (o, o - oh * u, o + oh * three[0]))
    return out


def in_space(c, waters, links, turn, tilt, scale, at, dot=0.045, k=0.95, more=()):
    """Molecules of water as balls and sticks, with a dotted line for each (H place, O place) of links."""
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    atoms = [(s, p) for w in waters for s, p in zip("OHH", w, strict=True)]
    bonds = [(3 * i, 3 * i + j, 1) for i in range(len(waters)) for j in (1, 2)]
    parts = list(more)
    for h, o in links:
        n = 6
        for j in range(n):
            q = h + (o - h) * (0.24 + 0.5 * j / (n - 1))
            p, z, _ = models._place(q, **view)
            parts.append((z, lambda p=p: c.circle(p, dot, n=16, color=MARK, fill=MARK, width=0.2)))
    return built(c, atoms, bonds, turn=turn, tilt=tilt, scale=scale, at=at, more=parts, k=k)


# ------------------------------------------------------------------------------------------ the net of ice
A, C = 4.506, 7.346                                # angstroms, data/F1/cod-1538173-ice (goto1990)
ZED = 0.0618


def net(na=2, nb=2, nc=1):
    """The places of the oxygen atoms in na by nb by nc cells, with x and y in the layers and z along the channels, and the
    pairs that a dotted line joins."""
    a1, a2 = np.array([A, 0, 0]), np.array([-A / 2, A * math.sqrt(3) / 2, 0])
    cell = [(1 / 3, 2 / 3, ZED), (2 / 3, 1 / 3, 0.5 + ZED), (2 / 3, 1 / 3, -ZED), (1 / 3, 2 / 3, 0.5 - ZED)]
    o = np.array([(u + i) * a1 + (v + j) * a2 + np.array([0, 0, (w + k) * C]) for i in range(na) for j in range(nb) for k in range(nc) for u, v, w in cell])
    return o, pairs(o)


def pairs(o):
    out = []
    for i in range(len(o)):
        for j in range(i):
            d = float(np.linalg.norm(o[i] - o[j]))
            if d < 3.0:
                assert 2.74 < d < 2.78
                out.append((i, j))
    return out


_o, _p = net(3, 3, 2)
_n = [sum(k in q for q in _p) for k in range(len(_o))]
assert max(_n) == 4                                # each molecule inside has four neighbours
assert {round(float(np.linalg.norm(_o[i] - _o[j])), 3) for i, j in _p} <= {2.754, 2.755, 2.756, 2.757, 2.764, 2.765, 2.766}


def rows(path, names):
    """The columns of a table in data/, as numbers where they are numbers."""
    with open(os.path.join(ROOT, "data", *path.split("/")), encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    return [[float(r[n]) for r in table] for n in names]


__all__ = ["A", "BAD", "BOIL", "C", "COLD", "FAMILY", "FLAT", "FORMULA", "GAP", "GOOD", "HALF", "HOT", "ICE", "ICE_FILL", "LINE", "LONE", "MARK", "OIL", "RHO_0",
           "RHO_ICE", "RHO_SEA", "SHARED", "TINT", "WATER_FILL", "WAX", "WET", "WOOD", "block", "celsius", "cross", "deg", "dots", "draw", "drop", "five", "five_pairs", "glass", "in_space", "line",
           "net", "pairs", "rounded", "rows", "step", "turned", "water"]
