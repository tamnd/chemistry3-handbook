"""Shared by the figures of O3, Chapter 6: axes, energy roads, the line of Eyring with its ellipse, the map of an elimination, and small icons.

    at = axes(c, (1, 6, 1, 4), (0, 2), (0, 8), [0, 1, 2], [0, 4, 8], "pressure, MPa", "factor")
    road(c, [(1, 1), (3, 3), (5, 0.5)])                 # an energy profile through its valleys and passes, in centimetres
    e = Eyring(PLAIN); e.dh, e.ds, e.ellipse(0.02)      # a line through measured constants, and the region of nine of ten results
    at = the_map(c, 2, 1, 4.0, Land(d=30))              # the map with its corners at (2, 1) and (6, 5)

The numbers of the text are checked here and in the programs with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _o3 import CENTRE, GREY, IN, LEFT_OVER, MODELS, OUT, POINT, RULED_OUT, STRUT, computed, cross, hook, measured, page, two
from _o3_ideas import box, card, link

from chb import molecule as mole
from chb.figlib import molecules, tint
from chb.figlib import physics as pl
from chb.figlib.tikz import FILL, MARK, Canvas

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "O3")
R, RT = 8.314462618, 8.314462618 * 298.15                # J/(mol K); at 25 °C in J/mol, and also in cm3 MPa/mol
OFTEN = 1.380649e-23 / 6.62607015e-34                    # k_B/h
PASS, WATER = "#6B4E8A", "#2563EB"
assert round(RT) == 2479


# ------------------------------------------------------------------------------------------------ words, frames, axes
def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42, **kw):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos, **kw)


def frame(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def way(c, x, y, length=0.9, colour="ink", above="", below=""):
    """The arrow of a reaction with its left end at x, and words over and under it."""
    c.arrow((x, y), (x + length, y), color=colour, width=0.9)
    if above:
        words(c, x + length / 2, y + 0.3, above, colour)
    if below:
        words(c, x + length / 2, y - 0.3, below, colour)


def axes(c, room, xs, ys, xticks, yticks, xname, yname, xwords=None, ywords=None):
    """Two plain axes. Gives a function that turns a pair of values into a place in centimetres."""
    x0, x1, y0, y1 = room
    at = lambda u, v: (x0 + (u - xs[0]) / (xs[1] - xs[0]) * (x1 - x0), y0 + (v - ys[0]) / (ys[1] - ys[0]) * (y1 - y0))
    c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for i, t in enumerate(xticks):
        c.tick(at(t, ys[0]), (0, 1), length=5)
        c.text((at(t, 0)[0], y0 - 0.3), STRUT + (xwords[i] if xwords else f"{t:g}"), color="mutedtext")
    for i, t in enumerate(yticks):
        c.tick(at(xs[0], t), (1, 0), length=5)
        c.text((x0 - 0.15, at(0, t)[1]), STRUT + (ywords[i] if ywords else f"{t:g}"), pos="left", gap=0, color="mutedtext")
    c.text(((x0 + x1) / 2, y0 - (0.75 if xticks else 0.3)), STRUT + xname)
    c.text((x0 - 0.1, y1 + 0.28), STRUT + yname, pos="right", gap=0)
    return at


def flask(c, x, y, h=1.5, fill="#C7D2FE", level=0.55):
    """A conical flask with the middle of its base at (x, y)."""
    w = 0.42 * h
    c.polygon([(x - w, y), (x + w, y), (x + w - level * 0.8 * w, y + 0.7 * level * h), (x - w + level * 0.8 * w, y + 0.7 * level * h)], fill=fill, color=None, layer=FILL)
    c.path([(x - 0.13 * h, y + h), (x - 0.13 * h, y + 0.62 * h), (x - w, y), (x + w, y), (x + 0.13 * h, y + 0.62 * h), (x + 0.13 * h, y + h)], color="ink", width=1.1)
    c.segment((x - 0.18 * h, y + h), (x + 0.18 * h, y + h), color="ink", width=1.1)


# ------------------------------------------------------------------------------------------------ an energy road
def road(c, points, colour="ink", width=1.6, ends=0.35, **kw):
    """A smooth road through its valleys and passes: level at each point. ends is a short flat piece at both sides. Gives the points."""
    pts = [(points[0][0] - ends, points[0][1])]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        t = np.linspace(0, 1, 40)
        pts += list(zip(x0 + t * (x1 - x0), y0 + (y1 - y0) * (1 - np.cos(math.pi * t)) / 2))
    pts.append((points[-1][0] + ends, points[-1][1]))
    c.path(pts, color=colour, width=width, **kw)
    return pts


def ground(c, pts, base, colour=GREY, k=0.86):
    """The earth below a road, down to the height base."""
    c.path([*pts, (pts[-1][0], base), (pts[0][0], base)], closed=True, color=None, fill=tint(colour, k), layer=FILL)


def marble(c, x, y, colour=PASS, r=0.13):
    c.circle((x, y + r), r, fill=tint(colour, 0.35), color=colour, width=1.0)


# ------------------------------------------------------------------------------------------------ rates
def table(folder, name):
    with open(os.path.join(ROOT, folder, "extract", name + ".csv")) as f:
        return list(csv.DictReader(f))


def _ester(ester, partner):
    rows = [r for r in table("circular-510-lines", "esters") if r["ester"] == ester and r["partner"] == partner]
    return [float(r["celsius"]) for r in rows], [float(r["k_L_per_mol_s"]) for r in rows]


class Eyring:
    """The least squares line of ln(k/T) against 1/T with equal weights; data is ([celsius], [k])."""

    def __init__(self, data):
        self.t, self.k = np.array(data[0], float) + 273.15, np.array(data[1], float)
        self.x, self.y = 1 / self.t, np.log(self.k / self.t)
        self.b, self.a = np.polyfit(self.x, self.y, 1)
        self.dh, self.ds = -self.b * R / 1e3, (self.a - math.log(OFTEN)) * R

    def line(self, x):
        return self.a + self.b * np.asarray(x, float)

    def cov(self, s):
        """The covariance of (enthalpy in kJ/mol, entropy in J/(mol K)) if ln k has the error s in each point."""
        m = np.c_[np.ones(len(self.x)), self.x]
        j = np.array([[0, -R / 1e3], [R, 0]])
        return j @ np.linalg.inv(m.T @ m) @ j.T * s * s

    def ellipse(self, s=0.02, share=0.9, n=160):
        """The region that holds this share of the results, and its half widths."""
        return ellipse((self.dh, self.ds), self.cov(s), share, n)


def ellipse(middle, cov, share=0.9, n=160):
    r = math.sqrt(-2 * math.log(1 - share))
    a = np.linspace(0, 2 * math.pi, n)
    pts = np.array(middle) + r * (np.linalg.cholesky(cov) @ np.array([np.cos(a), np.sin(a)])).T
    return pts, r * np.sqrt(np.diag(cov))


PLAIN = _ester("ethyl benzoate", "hydroxide")
NITRO = _ester("ethyl 4-nitrobenzoate", "hydroxide")
ACID = _ester("ethyl benzoate", "water with acid")
CHLORIDE = ([8, 16, 25, 35, 45], [8.62e-7, 2.72e-6, 9.24e-6, 3.15e-5, 1.04e-4])
_e = [Eyring(d) for d in (PLAIN, NITRO, ACID, CHLORIDE)]
assert [round(e.dh, 1) for e in _e] == [58.8, 50.0, 81.0, 93.7] and [round(e.ds) for e in _e] == [-96, -89, -107, -27]


def pressed():
    """The eight points of Kiselev for reaction II: pressures in MPa and constants."""
    rows = [r for r in table("diels-alder-pressure", "pressure") if r["reaction"] == "II"]
    return np.array([float(r["bar"]) / 10 for r in rows]), np.array([float(r["k_L_per_mol_s"]) for r in rows])


def warmed(name="II"):
    rows = [r for r in table("diels-alder-pressure", "temperature") if r["reaction"] == name]
    return [float(r["celsius"]) for r in rows], [float(r["k_L_per_mol_s"]) for r in rows]


# ------------------------------------------------------------------------------------------------ the map of an elimination
class Land:
    """Model heights in kJ/mol over x (share of C-H that is broken) and y (share of C-X that is broken). d is how much the upper
    edge is lower (a better leaving group), e how much the right edge is lower (a stronger base)."""

    def __init__(self, d=0.0, e=0.0, cation=150.0, carbanion=150.0, alkene=-20.0, wall=80.0):
        self.up, self.right, self.end, self.w = cation - d, carbanion - e, alkene - d - e, wall

    def __call__(self, x, y):
        return self.right * x * (1 - y) + self.up * (1 - x) * y + self.end * x * y + self.w * (x * (1 - x) + y * (1 - y))

    def slope(self, x, y):
        return (self.right * (1 - y) - self.up * y + self.end * y + self.w * (1 - 2 * x),
                -self.right * x + self.up * (1 - x) + self.end * x + self.w * (1 - 2 * y))

    def top(self):
        """The place of the pass inside the map, where both slopes are zero."""
        q = self.end - self.up - self.right
        return tuple(np.linalg.solve([[-2 * self.w, q], [q, -2 * self.w]], [-self.right - self.w, -self.up - self.w]))

    def way(self, step=0.004):
        """The road: down from the pass to both sides, as water runs. At the edge it goes along the edge."""
        x, y = self.top()
        q = self.end - self.up - self.right
        w, v = np.linalg.eigh([[-2 * self.w, q], [q, -2 * self.w]])
        u = v[:, 0] if w[0] < 0 else v[:, 1]
        u = u if u.sum() > 0 else -u
        out = []
        for s in (-1, 1):
            p = np.array([x, y]) + s * 0.01 * u
            pts = [p.copy()]
            for _ in range(3000):
                g = -np.array(self.slope(*p))
                g[(p <= 0) & (g < 0)] = 0
                g[(p >= 1) & (g > 0)] = 0
                n = np.hypot(*g)
                if n < 1e-9:
                    break
                p = np.clip(p + step * g / n, 0, 1)
                pts.append(p.copy())
                if np.hypot(*(p - (0 if s < 0 else 1))) < 0.01:
                    break
            out.append(pts)
        return [tuple(p) for p in out[0][::-1]] + [(x, y)] + [tuple(p) for p in out[1]]


for _d, _e2, _p, _h in ((0, 0, (0.479, 0.479), 110), (60, 0, (0.229, 0.604), 78), (0, 60, (0.604, 0.229), 78), (60, 60, (0.354, 0.354), 60)):
    _l = Land(_d, _e2)
    assert np.allclose(_l.top(), _p, atol=0.001) and round(_l(*_l.top())) == _h

LOW, HIGH = "#E4EFE7", "#B79E72"
STEPS = tuple(range(-60, 160, 20))


def _mix(a, b, t):
    p, q = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) for h in (a, b))
    return "#" + "".join(f"{round(v):02X}" for v in p + t * (q - p))


def the_map(c, x0, y0, size, land=None, route=True, ring=True, names=("C$-$H breaks", "C$-$X breaks"), steps=STEPS, n=56, corners=True):
    """The map in a square with its lower left corner at (x0, y0): colours for the height, lines each 20 kJ/mol, the road and the
    pass. land=None is an empty map. Gives the function from (x, y) to the page."""
    at = lambda x, y: (x0 + size * x, y0 + size * y)
    square = [at(0, 0), at(1, 0), at(1, 1), at(0, 1)]
    if land:
        c.path(square, closed=True, color=None, fill=shade(steps[-1] + 10), layer=FILL)
        walled = lambda a, b: land(a, b) if -1e-6 < a < 1 + 1e-6 and -1e-6 < b < 1 + 1e-6 else 1e7
        for v in reversed(steps):
            for p in pl.contour(walled, (-1 / n, 1 + 1 / n, -1 / n, 1 + 1 / n), v, n=n + 2):
                c.path([at(min(max(a, 0), 1), min(max(b, 0), 1)) for a, b in p], closed=True, color=None, fill=shade(v - 10), layer=FILL)
        for v in steps:
            for p in pl.contour(land, (0, 1, 0, 1), v, n=n):
                c.path([at(*q) for q in p], color="#8A7650", width=0.5)
    c.path(square, closed=True, color="ink", width=0.9)
    if land and route:
        pts = land.way()
        c.path([at(*p) for p in pts], color=PASS, width=1.8, layer=MARK)
        c.arrow(at(*pts[-8]), at(*pts[-1]), color=PASS, width=1.8)
    if land and ring:
        the_ring(c, at(*land.top()))
    if names:
        a = 0.95 if len(names[1]) < 13 else 1.1
        words(c, x0 + size / 2, y0 - 0.32, names[0])
        c.arrow((x0 + size / 2 + a, y0 - 0.32), (x0 + size / 2 + a + 0.55, y0 - 0.32), width=0.8)
        c.text((x0 - 0.32, y0 + size / 2), r"\rotatebox{90}{" + names[1] + "}", gap=0)
        c.arrow((x0 - 0.32, y0 + size / 2 + a), (x0 - 0.32, y0 + size / 2 + a + 0.55), width=0.8)
    if corners:
        words(c, x0, y0 - 0.32, "start")
        words(c, x0 + size, y0 + size + 0.28, "alkene")
    return at


def shade(v):
    """The colour of the map for a height."""
    return _mix(LOW, HIGH, min(max((v + 20) / 160, 0), 1))


def along(c, room, f, name, colour):
    """The height along a road over two edges of the map: f(s) for s from 0 to 2, with a valley at s = 1."""
    at = axes(c, room, (-0.1, 2.1), (-30, 60), [], [-20, 0, 20, 40], "along the road", "height, kJ/mol", ywords=["$-20$", "0", "20", "40"])
    s = np.linspace(0, 2, 121)
    c.path([at(t, f(t)) for t in s], color=PASS, width=1.6)
    for t in (0.75, 1.125):
        the_ring(c, at(t, f(t)), r=0.1)
    c.circle(at(1, 40), 0.07, fill=colour, color=colour)
    words(c, at(1, 0)[0], at(0, 30)[1], name, colour)
    words(c, at(0.1, 0)[0], at(0, -9)[1], "start")
    words(c, at(1.85, 0)[0], at(0, -27)[1], "alkene")


def the_ring(c, p, colour=PASS, r=0.13):
    c.circle(p, r, fill="white", color=colour, width=1.8, layer=MARK)


# ------------------------------------------------------------------------------------------------ drawn molecules
def _general(c, smiles, xy, at, colours, bond, dashed):
    mol = mole.read(smiles)
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    mol.xy = [xy[a.map] for a in mol.atoms]
    c.fixed = 1.0
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    for i, a in enumerate(mol.atoms):
        if a.symbol != "C" or a.charge:
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, molecules._side(mol, i, False), colours.get(a.map, "ink"))
    molecules._bonds(c, d, bond, set(), "lines")
    if dashed:
        p, q = (d.at[index[n]] for n in dashed)
        c.segment(p + 0.12 * (q - p), p + 0.7 * (q - p), color="white", width=4)
        c.segment(p + 0.02 * (q - p), p + 0.68 * (q - p), color=RULED_OUT, width=1.3, dash="dashed")
    molecules._electrons(c, d, set(), {}, "ink")
    return d, index


def general(c, smiles, xy, x, y, colours=None, bond=0.75, dashed=None):
    """A drawing from a SMILES string with atom maps, with its left side at x and its middle at y. xy has the place of each number in bonds.
    dashed is a pair of numbers (a carbon atom first) whose bond breaks. Gives the drawing and the function at(n)."""
    say = (colours or {}, bond, dashed)
    b = _general(Canvas(), smiles, xy, (0, 0), *say)[0].box
    d, index = _general(c, smiles, xy, (x - b[0], y - (b[1] + b[3]) / 2), *say)
    return d, lambda n: d.at[index[n]]


def dots(c, p, q, colour="ink", n=5, r=0.028):
    """A half bond between two places."""
    for t in np.linspace(0.12, 0.88, n):
        c.circle((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), r, fill=colour, color=colour, width=0.3)


def letter(c, x, y, text, colour="ink", r=0.17):
    c.circle((x, y), r, fill="white", color=None, layer=MARK)
    c.text((x, y), text, color=colour, gap=0)


def fragment(c, x, y, h=1.0, lg=1.0, far=0.0, double=None, colour="ink"):
    """H-C-C-X with its middle at (x, y). h and lg say how whole the bonds to H and X are: 1 whole, 0 gone, 0.5 dotted.
    double is 1 for a C=C bond, 0.5 for a dotted second line."""
    a, b = (x - 0.38, y), (x + 0.38, y)
    ph, px = (x - 0.38, y + 0.72 + 0.35 * (1 - h)), (x + 0.38, y - 0.72 - 0.35 * (1 - lg))
    double = double if double is not None else (1 if h == lg == 0 else 0)
    if double == 1:
        for s in (-0.045, 0.045):
            c.segment((a[0] + 0.17, y + s), (b[0] - 0.17, y + s), color=colour, width=1.1)
    else:
        c.segment((a[0] + 0.17, y), (b[0] - 0.17, y), color=colour, width=1.1)
        if double:
            dots(c, (a[0] + 0.1, y + 0.11), (b[0] - 0.1, y + 0.11), colour)
    for whole, p, q in ((h, a, ph), (lg, b, px)):
        s = 1 if q[1] > p[1] else -1
        if whole == 1:
            c.segment((p[0], p[1] + 0.17 * s), (q[0], q[1] - 0.17 * s), color=colour, width=1.1)
        elif whole:
            dots(c, (p[0], p[1] + 0.12 * s), (q[0], q[1] - 0.12 * s), colour, 4)
    c.text(a, "C", gap=0, color=colour)
    c.text(b, "C", gap=0, color=colour)
    if h:
        c.text(ph, "H", gap=0, color=IN)
    if lg:
        c.text(px, "X", gap=0, color=OUT)


def solid(c, atoms, bonds, x, y, scale=0.75, turn=-20.0, tilt=12.0, size=1.0):
    """Balls and sticks. atoms has ((x, y, z) in angstroms, letter, radius, colour), bonds has (i, j) or (i, j, "half").
    x of the model points to the right, y up and z to the reader."""
    a, b = math.radians(turn), math.radians(tilt)
    spin = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]) @ np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    at = [spin @ np.asarray(v[0], float) for v in atoms]
    on = lambda v: (x + scale * v[0], y + scale * v[1])
    parts = [(v[2], "ball", i) for i, v in enumerate(at)] + [((at[j[0]][2] + at[j[1]][2]) / 2, "stick", j) for j in bonds]
    for _, what, i in sorted(parts, key=lambda q: q[0]):
        if what == "ball":
            _, name, r, colour = atoms[i]
            c.circle(on(at[i]), size * r * scale, fill=colour, color="ink", width=0.6, layer=MARK)
            if name:
                c.text(on(at[i]), name, color="ink" if colour in ("white", "#FFFFFF") else "white", gap=0)
        else:
            p, q = at[i[0]], at[i[1]]
            u = (q - p) / np.linalg.norm(q - p)
            p, q = p + 0.8 * size * atoms[i[0]][2] * u, q - 0.8 * size * atoms[i[1]][2] * u
            if len(i) == 3:
                dots(c, on(p + 0.1 * u), on(q - 0.1 * u), "ink", 5, 0.035)
            else:
                c.segment(on(p), on(q), color="ink", width=2.0, layer=MARK)


def sn2_pass(n=0.5):
    """The pass of hydroxide with bromomethane by the rule of O1, Chapter 8: a bond of the part n is longer by 0.6 ln(1/n)."""
    left, right, s = 1.43 + 0.6 * math.log(1 / n), 1.94 + 0.6 * math.log(1 / (1 - n)), (2 * n - 1) / 3
    r = 1.09 * math.sqrt(1 - s * s)
    atoms = [((0, 0, 0), "C", 0.36, CENTRE), ((-left, 0, 0), "O", 0.42, IN), ((right, 0, 0), "Br", 0.5, OUT)]
    atoms += [((1.09 * s, r * math.cos(t), r * math.sin(t)), "H", 0.25, "white") for t in np.radians([90, 210, 330])]
    return atoms, [(0, 3), (0, 4), (0, 5), (0, 1, "half"), (0, 2, "half")]


def water(c, x, y, angle=0.0, r=0.17):
    """A water molecule: the oxygen ball at (x, y), and the middle between the two hydrogen balls points to the angle in degrees."""
    for d in (-52, 52):
        a = math.radians(angle + d)
        c.circle((x + 1.05 * r * math.cos(a), y + 1.05 * r * math.sin(a)), 0.6 * r, fill="white", color="ink", width=0.6, layer=MARK)
    c.circle((x, y), r, fill=tint(WATER, 0.45), color="ink", width=0.6, layer=MARK)


def ball(c, x, y, colour, name="", r=0.34, k=0.55, ink="ink"):
    c.circle((x, y), r, fill=tint(colour, k), color=colour, width=1.1, layer=MARK)
    if name:
        c.text((x, y), name, gap=0, color=ink)


__all__ = ["ACID", "CENTRE", "Canvas", "CHLORIDE", "Eyring", "FILL", "GREY", "HIGH", "IN", "LEFT_OVER", "LOW", "Land", "MARK", "MODELS", "NITRO", "OFTEN", "OUT", "PASS", "PLAIN", "POINT",
           "R", "RT", "RULED_OUT", "STEPS", "STRUT", "WATER", "along", "axes", "ball", "box", "card", "computed", "cross", "dots", "ellipse", "flask", "fragment", "frame", "general", "ground",
           "hook", "letter", "lines", "link", "marble", "math", "measured", "np", "page", "pl", "pressed", "road", "shade", "sn2_pass", "solid", "table", "the_map", "the_ring", "tint", "two",
           "warmed", "water", "way", "words"]
