"""Shared by the figures of Q2, Chapter 9: the page in centimetres, the colours of the methods, the runs of 108 balls
(data/Q2/argon-108), the small molecules of the force field MMFF94 and of GFN2-xTB (data/Q2/small-field), and the things that
come back on its pages: a graph, a spring, a box with balls, a molecule in space.

All numbers of the chapter are computed here or in the figure, and an `assert` compares them with the text.
"""

import csv
import random
from math import acos, atan2, cos, degrees, dist, exp, hypot, log, log10, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np

from chb import molecule as molecule_record
from chb.figlib import BACK, FILL, FULL, MARK, elements, models, molecules, table, tint
from chb.figlib import physics as pl

ROOT = Path(__file__).parents[2]
SMALL = "footnotesize"
MEASURED, HF, GRADIENT = "#111827", "#6B7280", "#15803D"          # an instrument; Hartree-Fock; a gradient functional
HYBRID, EXACT, FIELD = "#1D4ED8", "#BE123C", "#C2410C"            # a hybrid; a correlated method; a force field
XTB = "#0F6868"                                                    # GFN2-xTB, the quick method of Chapter 7
GREY, WARN = "#6B7280", "#BE123C"

R, HARTREE, BOHR = 8.314462618e-3, 2625.4996, 52.917721            # kJ/(mol K), kJ/mol, pm
SIGMA, EPSILON, MASS = 0.3486, 118 * R, 39.948                     # nm, kJ/mol, g/mol: argon
SIDE, CUT = (108 / 21.25) ** (1 / 3), 0.8                          # nm
COULOMB = 138.935458                                               # kJ nm/mol for two charges of a proton
assert (round(SIDE, 4), round(EPSILON, 4)) == (1.7193, 0.9811)


# ---------------------------------------------------------------------------------------------- the tables
def rows(name):
    with open(ROOT / "data" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def argon(name):
    """A table of the runs, each number as a number where it is one."""
    out = []
    for r in rows(f"Q2/argon-108/extract/{name}.csv"):
        d = {}
        for k, v in r.items():
            try:
                d[k] = float(v)
            except ValueError:
                d[k] = v
        out.append(d)
    return out


def places(run, time):
    """The 108 places of a moment, back in the box, in nm."""
    return [tuple(r[k] % SIDE for k in ("x_nm", "y_nm", "z_nm")) for r in argon("places") if r["run"] == run and r["time_ps"] == time]


def pair(r, sigma=SIGMA, epsilon=EPSILON):
    """The energy of two atoms of argon in kJ/mol."""
    s = (sigma / r) ** 6
    return 4 * epsilon * (s * s - s)


def push_of(r, sigma=SIGMA, epsilon=EPSILON):
    """The force between them, minus the slope, in kJ/(mol nm)."""
    s = (sigma / r) ** 6
    return 24 * epsilon * (2 * s * s - s) / r


def field(name):
    return rows(f"Q2/small-field/extract/{name}.csv")


_b = field("butane")
TURN = [int(r["angle_deg"]) for r in _b]
BY_FIELD = [float(r["mmff94_kJ_mol"]) - float(_b[-1]["mmff94_kJ_mol"]) for r in _b]
BY_XTB = [HARTREE * (float(r["gfn2_xtb_Eh"]) - float(_b[-1]["gfn2_xtb_Eh"])) for r in _b]
TERMS = ("stretch", "bend", "stretch_bend", "twist", "push_and_pull")
PARTS = {k: [float(r[k]) - float(_b[-1][k]) for r in _b] for k in TERMS}


def twist(angle, v):
    """Three cosines, in the form of the chapter."""
    a = radians(angle)
    return v[0] / 2 * (1 + cos(a)) + v[1] / 2 * (1 - cos(2 * a)) + v[2] / 2 * (1 + cos(3 * a))


def fit_twist(angles, energies):
    """The three heights with the smallest sum of squares, and the root of the mean square of the rest."""
    m = np.array([[twist(a, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] for a in angles])
    v = np.linalg.lstsq(m, np.array(energies), rcond=None)[0]
    return [float(x) for x in v], float(np.sqrt(np.mean((m @ v - np.array(energies)) ** 2)))


HEIGHTS, REST = fit_twist(TURN[::2], BY_XTB[::2])
assert ([round(v, 2) for v in HEIGHTS], round(REST, 2)) == ([8.21, -4.72, 12.17], 0.26)

_c = [r for r in rows("O1/turning-curves/extract/curves.csv") if r["molecule"] == "butane"]
BUTANE_MEASURED = [(float(r["angle_deg"]), float(r["energy_kJ_mol"])) for r in _c]


def shape(name, method="GFN2-xTB"):
    """The atoms of a shape: a list of (symbol, place in angstroms)."""
    return [(r["atom"], tuple(float(r[f"{k}_angstrom"]) for k in "xyz")) for r in field("shapes") if r["shape"] == name and r["method"] == method]


_e = [(100 * float(r["gfn2_angstrom"]), HARTREE * float(r["gfn2_xtb_Eh"])) for r in field("ethane-stretch")]
ETHANE = [(r, e - min(v for _, v in _e)) for r, e in _e]                    # pm, kJ/mol above the lowest point
_f = np.polyfit(*zip(*[q for q in ETHANE if abs(q[0] - 152) <= 6.2]), 2)
SPRING = (float(_f[0]), float(-_f[1] / (2 * _f[0])))                       # kJ/(mol pm^2) and pm
assert (round(SPRING[0], 4), round(SPRING[1], 1)) == (0.1313, 152.3), SPRING


def record(name):
    """The atoms of a record of structures/, in the same form."""
    mol, at = molecule_record.solid(molecules.structure(f"structures/{name}.yaml"))
    return [(a.symbol, tuple(p)) for a, p in zip(mol.atoms, at)]


def turned(atoms, i, j, k, along="x"):
    """The atoms in a frame with the middle of i and j at zero, the arrow from i to j along x or toward the reader, and k above it."""
    p = np.array([q for _, q in atoms])
    p -= (p[i] + p[j]) / 2
    a = (p[j] - p[i]) / np.linalg.norm(p[j] - p[i])
    b = p[k] - p[i]
    b = b - (b @ a) * a
    b /= np.linalg.norm(b)
    n = np.cross(a, b)
    q = p @ (np.array([a, b, n]).T if along == "x" else np.array([n, b, a]).T * np.array([1.0, 1.0, 1.0]))
    if along != "x":
        q[:, 0] *= 1.0 if np.linalg.det(np.array([n, b, a])) > 0 else -1.0
    return [(s, tuple(float(v) for v in r)) for (s, _), r in zip(atoms, q)]


# ---------------------------------------------------------------------------------------------- drawing
def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, s, pos="center", color="ink", **kw):
    c.text((x, y), s, pos=pos, color=color, **kw)


def arrow(c, p, q, color="ink", width=1.1, **kw):
    c.arrow(p, q, color=color, width=width, **kw)


def rect(c, x0, y0, x1, y1, color="ink", fill=None, width=0.8, k=0.8, layer=None):
    """A rectangle; fill is a colour that is used as a tint."""
    kw = {} if layer is None else {"layer": layer}
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=tint(fill, k) if fill else None, **kw)


def card(c, x0, y0, x1, y1, lines, color="ink", k=0.88, width=0.9, words_color="ink", **kw):
    """A box with one or more lines of words in its middle."""
    rect(c, x0, y0, x1, y1, color=color, fill=color, k=k, width=width)
    lines = [lines] if isinstance(lines, str) else lines
    for i, s in enumerate(lines):
        words(c, (x0 + x1) / 2, (y0 + y1) / 2 + 0.23 * (len(lines) - 1) - 0.46 * i, s, color=words_color, **kw)


def graph(c, where, xr, yr, xt, yt, xname, yname, over=0.18, low=0.75, high=0.45, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def through(c, f, points, color=FIELD, width=1.6, dash="solid", layer=None):
    """A line through the points of a table. Where it leaves the frame at the top or at the foot it is cut."""
    kw = {} if layer is None else {"layer": layer}
    lo, hi, part = f.yr[0], f.yr[1], []
    points = [p for p in points if f.xr[0] - 1e-9 <= p[0] <= f.xr[1] + 1e-9]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        a, b = 0.0, 1.0
        for edge, sign in ((lo, 1), (hi, -1)):
            u, v = sign * (y0 - edge), sign * (y1 - edge)
            if u < 0 and v < 0:
                a, b = 1.0, 0.0
            elif u < 0:
                a = max(a, u / (u - v))
            elif v < 0:
                b = min(b, u / (u - v))
        if a >= b:
            if len(part) > 1:
                c.path(part, color=color, width=width, dash=dash, **kw)
            part = []
            continue
        p, q = f(x0 + a * (x1 - x0), y0 + a * (y1 - y0)), f(x0 + b * (x1 - x0), y0 + b * (y1 - y0))
        part = part or [p]
        part.append(q)
        if b < 1:
            c.path(part, color=color, width=width, dash=dash, **kw)
            part = []
    if len(part) > 1:
        c.path(part, color=color, width=width, dash=dash, **kw)


def measured(c, points, color=MEASURED, r=0.08):
    """Filled dots: somebody measured these."""
    for p in points:
        c.circle(p, r, color=color, width=0.5, fill=color, layer=MARK)


def computed(c, points, color=FIELD, r=0.085, square=False):
    """Open rings, or open squares for a second kind: a program computed these for this book."""
    for x, y in points:
        if square:
            rect(c, x - 0.9 * r, y - 0.9 * r, x + 0.9 * r, y + 0.9 * r, color=color, width=1.0, layer=MARK)
            c.path([(x - 0.8 * r, y - 0.8 * r), (x + 0.8 * r, y - 0.8 * r), (x + 0.8 * r, y + 0.8 * r), (x - 0.8 * r, y + 0.8 * r)], closed=True,
                   color=color, width=1.0, fill="white", layer=MARK)
        else:
            c.circle((x, y), r, color=color, width=1.0, fill="white", layer=MARK)


def ball(c, x, y, r=0.2, color=FIELD, k=0.55, width=0.8, layer=MARK):
    """A ball of a force field: orange, and lighter for a second kind."""
    c.circle((x, y), r, color=color, width=width, fill=tint(color, k), layer=layer)


def spring(c, p, q, turns=6, high=0.13, color="ink", width=0.9, end=0.12):
    """A spring from p to q."""
    (x0, y0), (x1, y1) = p, q
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    pts = [(x0, y0), (x0 + end * ux, y0 + end * uy)]
    for i in range(2 * turns):
        s, h = end + (d - 2 * end) * (i + 0.5) / (2 * turns), high * (1 if i % 2 else -1)
        pts.append((x0 + s * ux - h * uy, y0 + s * uy + h * ux))
    c.path(pts + [(x1 - end * ux, y1 - end * uy), (x1, y1)], color=color, width=width)


def box_in_space(c, balls, at, scale, turn=-28.0, tilt=18.0, r=0.105, color=FIELD, side=SIDE, lit=()):
    """The box and its balls, seen from outside. The balls that are far away are lighter and smaller."""
    def spot(p):
        q = models.view([p[0] - side / 2, p[1] - side / 2, p[2] - side / 2], turn, tilt)
        g = 9.0 / (9.0 - q[2])
        return (at[0] + scale * g * q[0], at[1] + scale * g * q[1]), float(q[2])
    corners = [(i * side, j * side, k * side) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    depth = {p: spot(p)[1] for p in corners}
    far = min(corners, key=depth.get)
    for a in corners:
        for b in corners:
            if a < b and sum(u != v for u, v in zip(a, b)) == 1:
                hidden = far in (a, b)
                c.path([spot(a)[0], spot(b)[0]], color=GREY, width=0.6 if hidden else 1.0, dash="dashed" if hidden else "solid",
                       layer=BACK if hidden else MARK)
    spots = sorted((spot(p)[::-1] + (i,) for i, p in enumerate(balls)), key=lambda t: t[0])
    low, high = spots[0][0], spots[-1][0]
    for z, p, i in spots:
        s = (z - low) / (high - low)
        hue = WARN if i in lit else color
        c.circle(p, scale * r * (0.85 + 0.3 * s), color=hue, width=0.7, fill=tint(hue, 0.15 if i in lit else 0.86 - 0.42 * s), layer=FILL)


def bonds_of(atoms):
    """The pairs of atoms that share a bond, from the distances."""
    reach = {"H": 0.35, "C": 0.8, "O": 0.75, "N": 0.75}
    return [(i, j) for i in range(len(atoms)) for j in range(i) if dist(atoms[i][1], atoms[j][1]) < reach[atoms[i][0]] + reach[atoms[j][0]]]


def molecule(c, atoms, at, scale=0.75, turn=0.0, tilt=0.0, size=1.0, middle=True, light=False, bonds=None):
    """Balls and sticks from the places of the atoms. Gives back the point of each atom on the page."""
    mid = np.mean([p for _, p in atoms], axis=0) if middle else np.zeros(3)
    spot = [models._place(np.array(p) - mid, turn, tilt, at, scale) for _, p in atoms]
    parts = []
    for i, j in bonds or bonds_of(atoms):
        a, b = np.array(atoms[i][1]) - mid, np.array(atoms[j][1]) - mid
        d = np.linalg.norm(b - a)
        a, b = (models._place(a + t * (b - a), turn, tilt, at, scale)[0]
                for t in (0.9 * size * models.radius(atoms[i][0]) / d, 1 - 0.9 * size * models.radius(atoms[j][0]) / d))
        parts.append(((spot[i][1] + spot[j][1]) / 2, lambda a=a, b=b: c.segment(a, b, color=GREY, width=0.9 if light else 1.8)))
    for i, (s, _) in enumerate(atoms):
        p, z, g = spot[i]
        r = size * scale * g * models.radius(s)
        parts.append((z, lambda p=p, r=r, s=s: elements.atom(c, p, s, r, "none")))
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    return [tuple(float(v) for v in s[0]) for s in spot]


def grid_table(c, rows, head, widths, at, height=0.62, align="left", color=FIELD):
    """A table of words with a tinted head."""
    t = table.Table(c, rows, head=head, widths=widths, height=height, at=at, align=align)
    c.path([(at[0], at[1]), (at[0] + sum(widths), at[1]), (at[0] + sum(widths), at[1] - height), (at[0], at[1] - height)], closed=True,
           color=None, fill=tint(color, 0.88), layer=BACK)
    return t


def line_fit(points):
    """The slope and the start of the best straight line."""
    n, sx, sy = len(points), sum(p[0] for p in points), sum(p[1] for p in points)
    k = (n * sum(x * y for x, y in points) - sx * sy) / (n * sum(x * x for x, _ in points) - sx * sx)
    return k, (sy - k * sx) / n


__all__ = ["BACK", "BOHR", "BUTANE_MEASURED", "BY_FIELD", "BY_XTB", "COULOMB", "CUT", "EPSILON", "ETHANE", "EXACT", "FIELD", "FILL", "FULL",
           "GRADIENT", "GREY", "HARTREE", "HEIGHTS", "HF", "HYBRID", "MARK", "MASS", "MEASURED", "PARTS", "R", "REST", "ROOT", "SIDE",
           "SIGMA", "SMALL", "SPRING", "TERMS", "TURN", "WARN", "XTB", "acos", "argon", "arrow", "atan2", "ball", "bonds_of", "box_in_space",
           "card", "computed", "cos", "degrees", "dist", "exp", "field", "fit_twist", "graph", "grid_table", "hypot", "line_fit", "log",
           "log10", "measured", "models", "molecule", "np", "page", "pair", "pi", "places", "push_of", "radians", "random", "record", "rect",
           "rows", "shape", "sin", "spring", "sqrt", "table", "through", "tint", "turned", "twist", "words"]
