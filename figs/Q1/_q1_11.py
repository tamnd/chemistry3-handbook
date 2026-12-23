"""Shared by the figures of Q1, Chapter 11: two electrons at two protons, on the plane of two electrons and as curves.

Every number comes from data/Q1/h2-five-functions, and the known curve from data/P1/pachucki-2010. Lengths are in bohr or
picometres, and energies in electronvolts from two free atoms, if no other unit is named. A positive part of a function is
blue and full, a negative one orange and dashed. The first picture (both electrons in one orbital) is magenta and dashed, the
second one (one electron at each atom) green and full, their mixture blue-green with dashes and dots, the known curve black.
"""

import csv
import functools
import importlib.util
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
_spec = importlib.util.spec_from_file_location("h2_five", os.path.join(ROOT, "data", "Q1", "h2-five-functions", "fetch.py"))
H2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(H2)

SMALL, INK = "footnotesize", "#1F2328"
NARROW = 0.95 * FULL                                              # inches, for a block of 0.95 of the text
FIRST, SECOND, MIXED = "#A21CAF", "#15803D", "#0E7490"
PM = H2.BOHR
with open(os.path.join(ROOT, "data", "P1", "pachucki-2010", "extract", "h2-curve.csv"), encoding="utf-8") as _f:
    KNOWN = [(float(r["r_bohr"]), float(r["E_hartree"])) for r in csv.DictReader(_f)]


# ------------------------------------------------------------------------------------------------ words, lines, small things
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, pts, color, k=0.85):
    """A filled piece without an edge."""
    c.path(pts, closed=True, color=None, fill=tint(color, k), layer=FILL)


def proton(c, x, y, r=0.12, name=None, pos="below", color=INK):
    """A nucleus: a dark ball with a plus."""
    c.circle((x, y), r, n=40, color=None, fill=color)
    for dx, dy in ((0.55 * r, 0), (0, 0.55 * r)):
        c.segment((x - dx, y - dy), (x + dx, y + dy), color="white", width=0.8)
    if name:
        text(c, x, y + (-r if pos == "below" else r), name, pos=pos, gap=2)


def electron(c, x, y, number=None, r=0.19):
    """An electron as a counter: a white disc with its number, or a small full one without a number."""
    if number is None:
        c.circle((x, y), 0.1, n=30, color=None, fill=SQUARE)
        return
    c.circle((x, y), r, n=40, color=SQUARE, width=1.0, fill="white")
    text(c, x, y, str(number), SQUARE, gap=0)


def ball(c, x, y, r, k=0.82, dash="solid"):
    """The room of one atom."""
    c.circle((x, y), r, n=60, color=SQUARE, width=0.8, fill=tint(SQUARE, k), dash=dash)


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.2)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.2)


def bow(c, p, q, high, color=INK, width=1.0, arrow="->", dash="solid"):
    """A bent arrow from p to q, that rises by `high` to the left of its direction."""
    (x0, y0), (x1, y1) = p, q
    n = math.dist(p, q)
    ux, uy = -(y1 - y0) / n, (x1 - x0) / n
    pts = [(x0 + t * (x1 - x0) + 4 * high * t * (1 - t) * ux, y0 + t * (y1 - y0) + 4 * high * t * (1 - t) * uy) for t in np.linspace(0, 1, 30)]
    c.path(pts, color=color, width=width, arrow=arrow, dash=dash)


def upright(c, f, ticks, name=r"\mathrm{energy}", unit=r"\mathrm{eV}", digits=0, grid=True, over=0.3):
    """The axis at the left of a frame, with its ticks and with light lines across."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.path([f(x0, y0), f(x0, y1) + np.array([0, over])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        if grid:
            c.path([f(x0, t), f(x1, t)], color="light", width=0.4, layer=BACK)
        c.tick(f(x0, t), (1, 0))
        c.label(f(x0, t), f"{t:.{digits}f}", pos="left", size=SMALL, gap=2.6, tick=True)
    c.label(f(x0, y1) + np.array([0, over]), name + (rf"\;({unit})" if unit else ""), pos="right", gap=4)


def level_axis(c, f, ticks, at=None, unit="bohr", name=r"R", over=0.3, grid=False):
    """The axis of the distance at the foot of a frame, or at the height `at`."""
    (x0, x1), y = f.xr, f.yr[0] if at is None else at
    c.path([f(x0, y), f(x1, y) + np.array([over, 0])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        if grid:
            c.path([f(t, f.yr[0]), f(t, f.yr[1])], color="light", width=0.4, layer=BACK)
        c.tick(f(t, y), (0, 1))
        c.label(f(t, f.yr[0]), f"{t:g}", pos="below", size=SMALL, gap=2.6, tick=True)
    if name:
        c.label(f(x1, f.yr[0]) + np.array([over, 0]), rf"{name}\;(\mathrm{{{unit}}})", pos="below left", gap=11)


def zero(c, f, words=None, x=None):
    """The dashed line of two free atoms."""
    c.segment(f(f.xr[0], 0), f(f.xr[1], 0), color=GREY, width=0.9, dash="dashed")
    if words:
        text(c, *f(x if x is not None else f.xr[1], 0), words, "#4B5563", "above left" if x is None else "above", gap=3)


def line(c, f, g, a, b, color=TOTAL, width=1.6, dash="solid", n=110):
    """The curve y = g(x) from a to b, only where it is inside of the frame."""
    pts = [(x, g(x)) for x in np.linspace(a, b, n)]
    c.path([f(x, y) for x, y in pts if f.yr[0] - 1e-9 <= y <= f.yr[1] + 1e-9], color=color, width=width, dash=dash)


# ------------------------------------------------------------------------------------------------ energies
def ev(E):
    """Electronvolts above two free atoms."""
    return (E + 1) * H2.HARTREE


@functools.lru_cache(maxsize=None)
def best(name, R):
    """The energy of a function with its best size at the distance R."""
    g = {"orbitals": H2.orbitals, "atoms": H2.atoms, "mix": H2.mix}[name]
    return g(R, H2.lowest(lambda z: g(R, z), 0.7, 2.0, 32))


def smooth(xs, ys):
    """A smooth function through a table, with the slopes of its neighbours."""
    xs, ys = np.array(xs, float), np.array(ys, float)
    slopes = np.gradient(ys, xs)

    def g(x):
        i = min(max(int(np.searchsorted(xs, x)) - 1, 0), len(xs) - 2)
        h, t = xs[i + 1] - xs[i], (x - xs[i]) / (xs[i + 1] - xs[i])
        return float((1 + 2 * t) * (1 - t) ** 2 * ys[i] + t * (1 - t) ** 2 * h * slopes[i]
                     + t * t * (3 - 2 * t) * ys[i + 1] + t * t * (t - 1) * h * slopes[i + 1])
    return g


known = smooth(*zip(*KNOWN))
assert abs(ev(known(1.4)) + 4.748) < 0.001


def row(name, key, value):
    """One row of a table of the data folder."""
    return next(r for r in H2.table(name) if r[key] == value)


# ------------------------------------------------------------------------------------------------ the plane of two electrons
def one(z, z0, k=1.0):
    return k**1.5 / math.sqrt(math.pi) * math.exp(-k * abs(z - z0))


def pair(R, covalent, ionic, k=1.0):
    """The function covalent (AB + BA) + ionic (AA + BB) for both electrons on the line through the protons, normalized."""
    S = H2.areas(R, k)[0]
    n = math.sqrt((covalent**2 + ionic**2) * (2 + 2 * S * S) + 8 * covalent * ionic * S)

    def f(x, y):
        a1, b1, a2, b2 = one(x, -R / 2, k), one(x, R / 2, k), one(y, -R / 2, k), one(y, R / 2, k)
        return (covalent * (a1 * b2 + b1 * a2) + ionic * (a1 * a2 + b1 * b2)) / n
    return f


def plane(c, at, k, f, levels, reach=4.6, n=120, R=4.0, width=0.9):
    """The map of a function of two electrons: electron 1 to the right, electron 2 upwards, k cm for a bohr."""
    x0, y0 = at
    s = k * reach
    c.path([(x0 - s, y0 - s), (x0 + s, y0 - s), (x0 + s, y0 + s), (x0 - s, y0 + s)], closed=True, color="light", width=0.8)
    for sign, col, dash in ((1, PLUS, "solid"), (-1, MINUS, "dashed")):
        for i, v in enumerate(sorted(levels)):
            box = (-reach, reach, -reach, reach)
            # for the filling the function is zero at the edge of the sheet, so that each piece is closed
            for p in pl.contour(lambda a, b, sign=sign: f(a, b) if max(abs(a), abs(b)) < reach - 1e-9 else -sign * 1e-9, box, sign * v, n):
                if len(p) > 3:
                    c.path([(x0 + k * a, y0 + k * b) for a, b in p], closed=True, color=None, fill=tint(col, max(0.35, 0.9 - 0.11 * i)), layer=FILL)
            for p in pl.contour(f, box, sign * v, n):
                if len(p) > 3:
                    c.path([(x0 + k * a, y0 + k * b) for a, b in p], color=col, width=width, dash=dash)
    for a in (-R / 2, R / 2):
        c.segment((x0 + k * a, y0 - s), (x0 + k * a, y0 + s), color=GREY, width=0.4, dash="dashed")
        c.segment((x0 - s, y0 + k * a), (x0 + s, y0 + k * a), color=GREY, width=0.4, dash="dashed")
        text(c, x0 + k * a, y0 - s, "A" if a < 0 else "B", pos="below", gap=3)
        text(c, x0 - s, y0 + k * a, "A" if a < 0 else "B", pos="left", gap=3)


PLACES = {"AA": (0, 0), "BA": (1, 0), "AB": (0, 1), "BB": (1, 1)}   # the first letter is electron 1 (to the right), the second electron 2


def sheet(c, x, y, s, weights, shown=None, names=True, scale=1.0, words=False, color=None):
    """A sheet with four fields and a disc on each: its area goes with the square of the weight. `weights` has AA, BB, AB, BA."""
    c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color=GREY, width=0.8, fill="white", layer=BACK)
    c.segment((x + s / 2, y), (x + s / 2, y + s), color="light", width=0.8)
    c.segment((x, y + s / 2), (x + s, y + s / 2), color="light", width=0.8)
    for i, (key, w) in enumerate(zip(("AA", "BB", "AB", "BA"), weights, strict=True)):
        px, py = x + s * (0.25 + 0.5 * PLACES[key][0]), y + s * (0.25 + 0.5 * PLACES[key][1])
        col = color or (PLUS if w > 0 else MINUS)
        if abs(w) > 1e-9:
            c.circle((px, py), 0.21 * s * abs(w) * scale, n=50, color=col, width=0.9, fill=tint(col, 0.75), dash="solid" if w > 0 else "dashed")
        if shown is not None:
            small = s > 2 and 1e-9 < 0.21 * s * abs(w) * scale < 0.2                     # a small disc has its number under it
            text(c, px, py - (0.21 * s * abs(w) * scale + 0.24 if small else 0), shown[i], gap=0)
    if names:
        for t in (0, 1):
            text(c, x + s * (0.25 + 0.5 * t), y, "AB"[t], pos="below", gap=2)
            text(c, x, y + s * (0.25 + 0.5 * t), "AB"[t], pos="left", gap=2)
    if words:
        text(c, x + s / 2, y - 0.62, "electron 1", gap=0)


# ------------------------------------------------------------------------------------------------ the cloud of the molecule
def cloud(c, at, k, R=1.4, z=1.1938, ionic=0.2645, levels=(0.24, 0.12, 0.06, 0.03, 0.015, 0.0075), reach=(3.6, 2.9), n=110, fill=True):
    """The density of both electrons of the mixture, in a plane through the protons, k cm for a bohr."""
    S = H2.areas(R, z)[0]
    norm = (1 + ionic**2) * (2 + 2 * S * S) + 8 * ionic * S

    def d(x, y):
        a, b = (z**1.5 / math.sqrt(math.pi) * math.exp(-z * math.hypot(x - s * R / 2, y)) for s in (-1, 1))
        # one electron at x, the other one anywhere
        return 2 * ((1 + ionic**2 + 2 * ionic * S) * (a * a + b * b) + (2 * S * (1 + ionic**2) + 4 * ionic) * a * b) / norm

    low = min(levels)
    for v in sorted(levels):
        for p in pl.contour(d, (-reach[0], reach[0], -reach[1], reach[1]), v, n):
            if len(p) < 4:
                continue
            q = [(at[0] + k * a, at[1] + k * b) for a, b in p]
            if fill and math.dist(q[0], q[-1]) < 1e-6:
                c.path(q, closed=True, color=None, fill=tint(SQUARE, max(0.5, 0.95 - 0.055 * math.log2(v / low))), layer=FILL)
            c.path(q, color=SQUARE, width=0.9)


def molecule(c, x, y, s, r, left=(), right=(), names=True, k=0.82, dash="solid"):
    """Two atoms A and B with the numbers of the electrons that are at each of them."""
    for t, who, name in ((-1, left, "A"), (1, right, "B")):
        px = x + t * s / 2
        ball(c, px, y, r, k, dash)
        proton(c, px, y, 0.12)
        spots = {0: [], 1: [(t * 0.55 * r, 0.0)], 2: [(-0.05 * r, 0.6 * r), (0.05 * r, -0.6 * r)]}[len(who)]
        for (dx, dy), e in zip(spots, who):
            electron(c, px + dx, y + dy, e, 0.17)
        if names:
            text(c, px, y - r, name, pos="below", gap=2)


__all__ = ["BACK", "FILL", "FIRST", "FULL", "GREY", "H2", "INK", "KINETIC", "KNOWN", "MINUS", "MIXED", "NARROW", "PLUS", "PM", "SECOND", "SMALL",
           "SQUARE", "TOTAL", "area", "ball", "best", "bow", "cloud", "cross", "electron", "ev", "figure", "frame", "known", "level_axis", "line", "math",
           "molecule", "np", "one", "page", "pair", "plane", "proton", "row", "sheet", "smooth", "text", "tint", "upright", "zero"]
