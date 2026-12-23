"""Shared by the figures of Q1, Chapter 4: the spring and its ladder, the constants of nine molecules, the real curve of H2, and functions on a ball.

A positive part of a function is blue with a full line, a negative part is orange with a dashed line. The square of a function is purple.
Energies are in wavenumbers (per centimetre) or in kJ/mol. The constants are read from data/Q1, and the numbers of the text are checked with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL, INK, WALL = "footnotesize", "#1F2328", "#64748B"
MOST, NEAR = 5.0, 4.75                                            # inches, for a block of 0.95 and of 0.9 of the text
HBAR, C, U, NA, KB, H = 1.054571817e-34, 299792458.0, 1.66053906892e-27, 6.02214076e23, 1.380649e-23, 6.62607015e-34
MOLE = H * C * 100 * NA / 1000                                     # kJ/mol of one step of 1 per centimetre
WARM = KB * 298.15 / (H * C * 100)                                 # k_B T at 25 degrees Celsius, per centimetre
assert round(MOLE, 5) == 0.01196 and round(WARM, 1) == 207.2


# ------------------------------------------------------------------------------------------------ words and lines
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def box(c, x0, y0, x1, y1, color, k=0.88, layer=BACK, **kw):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(color, k), layer=layer, **kw)


def under(c, f, g, a, b, color=SQUARE, k=0.8, n=160, base=0.0):
    """The area between the curve g and the height `base`, from a to b."""
    xs = np.linspace(a, b, n)
    c.path([f(a, base)] + [f(x, g(x)) for x in xs] + [f(b, base)], closed=True, color=None, fill=tint(color, k), layer=FILL)


def wave(c, pts, base, width=1.7, fill=True, k=0.82):
    """A function as points of the drawing around the height `base`: blue and full above it, orange and dashed below it."""
    pts = [tuple(map(float, p)) for p in pts]
    runs, now = [], [pts[0]]
    for p, q in zip(pts, pts[1:]):
        a, b = p[1] - base, q[1] - base
        if a * b < 0:
            t = a / (a - b)
            m = (p[0] + t * (q[0] - p[0]), base)
            runs.append([*now, m])
            now = [m]
        now.append(q)
    runs.append(now)
    for r in runs:
        up = max(r, key=lambda p: abs(p[1] - base))[1] > base
        col = PLUS if up else MINUS
        if fill:
            c.path([(r[0][0], base), *r, (r[-1][0], base)], closed=True, color=None, fill=tint(col, k), layer=FILL)
        c.path(r, color=col, width=width, dash="solid" if up else "dashed")


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.0)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.0)


ATOM = {"H": ("#F6F7F9", 0.8), "D": ("#C7D8F0", 0.8), "T": ("#8FB3E3", 0.8), "C": ("#59616D", 1.0), "N": ("#4C78C8", 0.95), "F": ("#7FB04A", 0.9), "O": ("#D9534F", 0.95), "Cl": ("#57B35C", 1.25), "I": ("#8C5BB5", 1.5)}


def atom(c, x, y, r, kind, name=False):
    """One atom as a ball with a light spot."""
    col = ATOM[kind][0]
    c.circle((x, y), r, n=60, color=INK, fill=col, width=0.7)
    c.circle((x - 0.32 * r, y + 0.36 * r), 0.24 * r, n=30, color=None, fill=tint(col, 0.65))
    if name:
        text(c, x, y - 0.05 * r, kind, INK if kind in "HDT" else "white", gap=0)


# ------------------------------------------------------------------------------------------------ the constants
def rows(*parts):
    with open(os.path.join(ROOT, "data", *parts), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


MASS = {r["atom"]: float(r["mass_u"]) for r in rows("Q1", "diatomic-constants", "extract", "masses.csv")}
MOL = {r["formula"]: r for r in rows("Q1", "diatomic-constants", "extract", "constants.csv")}
LINES = [(int(r["j_upper"]), float(r["frequency_mhz"])) for r in rows("Q1", "co-lines", "extract", "co-lines.csv")]


def red(name):
    """The reduced mass in u."""
    a, b = MASS[MOL[name]["atom_a"]], MASS[MOL[name]["atom_b"]]
    return a * b / (a + b)


def con(name, key):
    return float(MOL[name][key] or 0)


def height(name, v):
    """The level v above the lowest point of the valley, per centimetre."""
    h = v + 0.5
    return con(name, "we") * h - con(name, "wexe") * h * h + con(name, "weye") * h ** 3


def first(name):
    return height(name, 1) - height(name, 0)


def stiff(name):
    return red(name) * U * (2 * math.pi * C * 100 * con(name, "we")) ** 2


def spread(name):
    """The spread of the bond in the lowest state in pm, for a perfect spring."""
    return 1e12 * math.sqrt(HBAR / (2 * red(name) * U * 2 * math.pi * C * 100 * con(name, "we")))


def rest(name):
    """The zero-point energy in kJ/mol."""
    return height(name, 0) * MOLE


assert [round(stiff(n)) for n in ("H2", "D2", "HCl", "N2", "CO")] == [575, 576, 516, 2295, 1902]
assert [round(first(n), 1) for n in ("H2", "DCl", "CO", "I2")] == [4158.5, 2091.1, 2143.2, 213.3]
assert [round(rest(n), 2) for n in ("H2", "D2")] == [25.96, 18.45] and round(spread("H2"), 2) == 8.72


# ------------------------------------------------------------------------------------------------ the spring
def psi(v, q):
    """The function of the level v of a spring at q = x/b, with area one of its square."""
    a, b = 0.0, math.pi ** -0.25 * np.exp(-np.asarray(q, float) ** 2 / 2)
    for n in range(v):
        a, b = b, math.sqrt(2 / (n + 1)) * q * b - math.sqrt(n / (n + 1)) * a
    return b


def ball(v, q):
    """The chance of a ball with the energy of the level v, per unit of q."""
    a2 = 2 * v + 1
    return 1 / (math.pi * math.sqrt(a2 - q * q))


_q = np.linspace(-9, 9, 6001)
for _v in (0, 1, 3, 12):
    assert abs(np.sum(psi(_v, _q) ** 2) * (_q[1] - _q[0]) - 1) < 1e-6


# ------------------------------------------------------------------------------------------------ the turning molecule
def shares(name, kelvin, top=80):
    """The share of the molecules on each level J, with stretching left out."""
    b = con(name, "be") - con(name, "alphae") / 2
    kt = KB * kelvin / (H * C * 100)
    w = [(2 * j + 1) * math.exp(-b * j * (j + 1) / kt) for j in range(top)]
    return [x / sum(w) for x in w]


assert max(range(80), key=shares("CO", 298.15).__getitem__) == 7 and round(shares("CO", 298.15)[7], 4) == 0.0825

FORMS = {(1, 0): lambda c, s, f: c, (1, 1): lambda c, s, f: s * np.cos(f),
         (2, 0): lambda c, s, f: (3 * c * c - 1) / 2, (2, 1): lambda c, s, f: 2 * s * c * np.cos(f), (2, 2): lambda c, s, f: s * s * np.cos(2 * f),
         (3, 0): lambda c, s, f: (5 * c ** 3 - 3 * c) / 2, (3, 1): lambda c, s, f: s * (5 * c * c - 1) * np.cos(f) / 2.066,
         (3, 2): lambda c, s, f: s * s * c * np.cos(2 * f) / 0.385, (3, 3): lambda c, s, f: s ** 3 * np.cos(3 * f)}


def eye(azimuth, elevation):
    """The three directions of a view: right and up on the page, and toward the eye."""
    a, e = math.radians(azimuth), math.radians(elevation)
    n = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    r = np.array([-math.sin(a), math.cos(a), 0.0])
    return r, np.cross(n, r), n


def on_page(p, at, r, view):
    e = eye(*view)
    p = np.asarray(p, float)
    return np.stack([at[0] + r * (p @ e[0]), at[1] + r * (p @ e[1])], axis=-1)


def globe(c, at, r, j, m, view=(-35, 22), step=10):
    """The real function (J, M) on a ball: blue is plus, orange is minus, and pale is near zero. Only the near side."""
    form, (_, _, n) = FORMS[j, m], eye(*view)
    c.circle(at, r, n=90, color=INK, width=0.7)
    rad = math.radians
    for t0 in range(0, 180, step):
        for f0 in range(0, 360, step):
            t, f = rad(t0 + step / 2), rad(f0 + step / 2)
            mid = np.array([math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)])
            if mid @ n < -0.12:
                continue
            v = float(form(math.cos(t), math.sin(t), f))
            pts = []
            for a, b in ((t0, f0), (t0 + step, f0), (t0 + step, f0 + step), (t0, f0 + step)):
                p = np.array([math.sin(rad(a)) * math.cos(rad(b)), math.sin(rad(a)) * math.sin(rad(b)), math.cos(rad(a))])
                d = p @ n
                if d < 0:                                          # behind the edge of the ball: pull it to the edge
                    p = p - d * n
                    p = p / np.linalg.norm(p)
                pts.append(on_page(p, at, r, view))
            col = tint(PLUS if v > 0 else MINUS, 1 - 0.85 * min(1.0, abs(v)))
            c.path(pts, closed=True, color=col, fill=col, width=0.2, layer=FILL)


def great(c, at, r, view, normal, color=INK, width=0.7, back=True):
    """The circle of the ball around the direction `normal`: full on the near side, dashed on the far side."""
    n = np.asarray(normal, float) / np.linalg.norm(normal)
    a = np.cross(n, [0.3, 0.5, 0.8])
    a /= np.linalg.norm(a)
    b, near = np.cross(n, a), eye(*view)[2]
    pts = [math.cos(t) * a + math.sin(t) * b for t in np.linspace(0, 2 * math.pi, 181)]
    for front in ((False, True) if back else (True,)):
        run = []
        for p in [*pts, None]:
            if p is not None and (p @ near >= 0) == front:
                run.append(on_page(p, at, r, view))
                continue
            if len(run) > 1:
                c.path(run, color=color if front else tint(color, 0.5), width=width, dash="solid" if front else "dashed")
            run = []


def rungs(c, x0, x1, ys, color=TOTAL, width=1.5):
    for y in ys:
        c.segment((x0, y), (x1, y), color=color, width=width)


__all__ = ["ATOM", "BACK", "C", "FILL", "FORMS", "FULL", "GREY", "H", "HBAR", "INK", "KB", "KINETIC", "LINES", "MASS", "MINUS", "MOLE", "MOST", "NA", "NEAR", "PLUS", "POTENTIAL",
           "ROOT", "SMALL", "SQUARE", "TOTAL", "U", "WALL", "WARM", "atom", "ball", "box", "con", "cross", "eye", "first", "frame", "globe", "great", "height", "math", "np", "on_page",
           "page", "pl", "psi", "red", "rest", "rows", "rungs", "shares", "spread", "stiff", "text", "tint", "under", "wave"]
