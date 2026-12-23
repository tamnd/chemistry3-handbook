"""Shared by the figures of O1 Chapter 5: Newman circles with a price on each hidden pair, chains of carbon with any turn
angles, and the curves of ethane, propane and butane.

The turn angle is 0 when the two ends hide each other and 180° when they stand opposite. Energies are in kJ/mol, lengths in
ångströms, and the page is in centimetres.
"""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np
from _o1 import CENTRE, PT, STRUT, page, tint
from _o1_numbers import AXIAL, FORMATION, SHAPE, R, ratio

from chb.figlib import molecules
from chb.figlib import physics as ph

COLOURS = "real"
RT = R * 298.15
DEAR, CHEAP, COLD = "#BE123C", "#0F6868", "#1D4ED8"      # a hidden pair, a free place, the curve of the prices
GAUCHE, TOP, BOTH = SHAPE["butane gauche"], SHAPE["butane eclipsed"], SHAPE["butane eclipsed, ends together"]
HH = SHAPE["ethane eclipsed"] / 3                        # the prices of the three hidden pairs
MH = (TOP - HH) / 2
MM = BOTH - 2 * HH
assert [round(v, 1) for v in (HH, MH, MM)] == [4.2, 5.9, 10.7]

CH3, H = ("C", 3), ("H", 0)


# ------------------------------------------------------------------------------------------------ shares
def weights(energies, celsius=25.0):
    return np.exp(-np.asarray(energies, float) / (R * (celsius + 273.15)))


def shares(energies, celsius=25.0):
    w = weights(energies, celsius)
    return w / w.sum()


SHARE = shares((0, GAUCHE, GAUCHE))
assert [round(100 * float(v), 1) for v in SHARE] == [69.8, 15.1, 15.1]


# ------------------------------------------------------------------------------------------------ curves
def _terms(first, second, gauche):
    """The curve a(1+cos φ)/2 + b(1-cos 2φ)/2 + c(1+cos 3φ)/2 with the energies first at 0°, second at 120°, gauche at 60°."""
    return np.linalg.solve([[1, 0, 1], [0.25, 0.75, 1], [0.75, 0.75, 0]], [first, second, gauche])


def curve(first, second, gauche):
    a, b, d = _terms(first, second, gauche)

    def v(degrees):
        t = np.radians(degrees)
        return a * (1 + np.cos(t)) / 2 + b * (1 - np.cos(2 * t)) / 2 + d * (1 + np.cos(3 * t)) / 2

    return v


butane_prices = curve(BOTH, TOP, GAUCHE)


def three_hills(height):
    return lambda degrees: height * (1 + np.cos(3 * np.radians(degrees))) / 2


@cache
def measured(name):
    """The points of the measured curve from data/O1/turning-curves: angles and energies."""
    with open(Path(__file__).resolve().parents[2] / "data/O1/turning-curves/extract/curves.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["molecule"] == name]
    return np.array([[float(r["angle_deg"]), float(r["energy_kJ_mol"])] for r in rows]).T


# ------------------------------------------------------------------------------------------------ circles
def clock(deg, r=1.0):
    """A direction on the face of a clock, by its angle from the top, with the clock."""
    t = math.radians(90 - deg)
    return r * np.array([math.cos(t), math.sin(t)])


def group(c, p, what, d=(1, 0), color=None):
    """CH3 or H with the atom of the bond at p. d is the direction of the bond, for the side of the letters."""
    symbol, h = what
    side = "left" if d[0] < -0.3 else "right"
    return molecules._letters(c, p, symbol, h, side, color)


def circle(c, o, front, back, angle, r=0.42, reach=0.95, front_color=None, back_color=None, line=0.9, off=16):
    """A Newman circle: front and back are three groups each with the clock, the first of the front at the top and the first
    of the back `angle` degrees from it. Hidden groups stand `off` degrees beside the ones in front, and a little farther."""
    o = np.asarray(o, float)
    hidden = min(angle % 120, 120 - angle % 120) < 5
    for names, start, inner, color, more in ((front, 0.0, 0.0, front_color, 0.0),
                                             (back, angle + (off if hidden else 0), r, back_color, 0.16 if hidden else 0.0)):
        for k, what in enumerate(names):
            d = clock(start + 120 * k)
            end = o + (reach + more) * d
            col = color[k] if isinstance(color, (list, tuple)) else color
            boxes = group(c, end, what, (-1, 0) if hidden and not inner and d[1] > 0.9 else d, col)
            c.segment(o + inner * d, end - molecules._leave(end, o, boxes) * d, color=col or "ink", width=line)
    c.circle(o, r, color="ink", width=line)
    c.circle(o, 0.7 * PT, n=12, color="ink", fill="ink", width=0.2)


BUTANE = ((CH3, H, H), (CH3, H, H))
ETHANE = ((H, H, H), (H, H, H))
PROPANE = ((CH3, H, H), (H, H, H))


def price(one, two):
    return {0: HH, 1: MH, 2: MM}[(one == CH3) + (two == CH3)]


def hidden_pairs(front, back, turns):
    """The three pairs that hide each other when the back is turned by turns × 120°, and the sum of their prices."""
    pairs = [(front[k], back[(k - turns) % 3]) for k in range(3)]
    return pairs, sum(price(*p) for p in pairs)


for turns, want in ((0, BOTH), (1, TOP), (2, TOP)):
    assert abs(hidden_pairs(*BUTANE, turns)[1] - want) < 1e-9


# ------------------------------------------------------------------------------------------------ chains in space
B, H_LENGTH = 1.53, 1.09
TETRA = math.acos(-1 / 3)


def _unit(v):
    return v / np.linalg.norm(v)


def carbons(turns, b=B):
    """The carbon atoms of a chain with these turn angles in degrees, one for each inner bond."""
    pts = [np.zeros(3), np.array([b, 0, 0]), np.array([b - b * math.cos(TETRA), b * math.sin(TETRA), 0])]
    for t in np.radians(turns):
        u = _unit(pts[-1] - pts[-2])
        v = pts[-2] - pts[-3]
        n = _unit(np.cross(v, u))
        m = np.cross(n, u)
        pts.append(pts[-1] + b * (-math.cos(TETRA) * u + math.sin(TETRA) * (math.cos(t) * m + math.sin(t) * n)))
    return np.array(pts)


def chain(turns, ends=(180.0, 180.0)):
    """All atoms of an open chain CnH2n+2 in the order of its record: the carbons, then the hydrogens atom by atom.
    ends turns the two methyl groups."""
    p = carbons(turns)
    out = [*p]
    for k in range(len(p)):
        if k in (0, len(p) - 1):
            a, far = (p[1], p[2]) if k == 0 else (p[-2], p[-3])
            u, w = _unit(a - p[k]), far - a
            x = _unit(w - np.dot(w, u) * u)
            y = np.cross(u, x)
            for q in np.radians([ends[0 if k == 0 else 1] + s for s in (0, 120, 240)]):
                out.append(p[k] + H_LENGTH * (math.cos(TETRA) * u + math.sin(TETRA) * (math.cos(q) * x + math.sin(q) * y)))
        else:
            u, v = _unit(p[k] - p[k - 1]), _unit(p[k] - p[k + 1])
            half = _unit(u + v)
            side = _unit(np.cross(u, v))
            for s in (1, -1):
                out.append(p[k] + H_LENGTH * (half / math.sqrt(3) + s * math.sqrt(2 / 3) * side))
    return np.array(out)


def ends(xyz, n):
    return float(np.linalg.norm(xyz[0] - xyz[n - 1]))


def ethane(angle):
    """Ethane of ideal shape: the atoms in the order of the record, the bond along x, the back half turned by `angle`."""
    c1, c2 = np.array([-B / 2, 0, 0]), np.array([B / 2, 0, 0])
    s, k = math.sin(TETRA), -math.cos(TETRA)
    one = [c1 + H_LENGTH * np.array([-k, s * math.cos(a), s * math.sin(a)]) for a in np.radians((0, 120, 240))]
    two = [c2 + H_LENGTH * np.array([k, s * math.cos(a), s * math.sin(a)]) for a in np.radians((angle, angle + 120, angle + 240))]
    return np.array([c1, c2, *one, *two])


for t, d in ((0, 2.55), (60, 2.93), (180, 3.85)):
    assert abs(ends(chain([t]), 4) - d) < 0.01


# ------------------------------------------------------------------------------------------------ words and axes
def words(c, x, y, t, **kw):
    c.text((x, y), STRUT + t, **kw)


def turn_axes(c, box, top, yticks, words_y=r"E\,/\,(\mathrm{kJ/mol})", half=False):
    """Energy against the turn angle, from 0 to 360 degrees (or to 180)."""
    last = 180 if half else 360
    f = ph.Frame(c, (0, last), (0, top), box=box)
    f.axes("", "", xticks=range(0, last + 1, 60), yticks=yticks, over=0.0)
    c.label(f(0, top), words_y, pos="above", gap=5)
    c.text((np.mean(box[::2]), box[1] - 0.85), "turn angle in degrees")
    return f


def lighter(c, x, y, k=1.0, level=0.6):
    """A transparent lighter with its lower left corner at (x, y), 1.8k wide and 4.9k high, filled to `level`."""
    def at(pts):
        return [(x + k * a, y + k * b) for a, b in pts]

    (a, b), (d, e) = at([(0, 0), (1.8, 4.1)])
    c.rounded_rect(a, b, d, e, 0.18 * k, fill="white", color="ink", width=1.0)
    high = 0.12 + 3.85 * level
    c.path(at([(0.12, 0.12), (1.68, 0.12), (1.68, high), (0.12, high)]), closed=True, fill=tint(COLD, 0.82), color=None)
    c.path(at([(0.12, high), (1.68, high)]), color="muted", width=0.8)
    c.path(at([(0.9, 0.5), (0.9, 4.1)]), color="muted", width=1.6 * k)
    c.polygon(at([(0, 4.15), (1.8, 4.15), (1.8, 4.85), (0.75, 4.85), (0.55, 4.6), (0, 4.6)]), fill="#D6D9DE", color="ink", width=0.9)
    c.circle(at([(0.33, 4.8)])[0], 0.24 * k, fill="#B9BEC6", color="ink", width=0.8)
    c.polygon(at([(1.8, 4.3), (2.2, 4.4), (2.2, 4.6), (1.8, 4.85)]), fill=DEAR, color="ink", width=0.8)


def turn_arrow(c, o, r, start, stop, color="accent", width=1.2, dash="solid"):
    """An arrow with the clock, from start to stop in degrees from the top, on a circle of radius r about o."""
    pts = [np.asarray(o, float) + clock(a, r) for a in np.linspace(start, stop, 40)]
    c.path(pts, color=color, width=width, arrow="->", dash=dash)


__all__ = ["AXIAL", "BOTH", "BUTANE", "CENTRE", "CH3", "CHEAP", "COLD", "DEAR", "ETHANE", "FORMATION", "GAUCHE", "H", "HH", "MH", "MM", "PROPANE",
           "PT", "R", "RT", "SHAPE", "SHARE", "STRUT", "TOP", "butane_prices", "carbons", "chain", "circle", "clock", "curve",
           "ends", "ethane", "group", "hidden_pairs", "lighter", "measured", "page", "ph", "price", "ratio", "shares", "three_hills", "tint",
           "turn_arrow", "turn_axes", "weights", "words"]
