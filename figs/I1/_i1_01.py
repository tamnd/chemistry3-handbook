"""Shared by the figures of I1, Chapter 1: the map of the main groups, the measured numbers, and small graphs in centimetres.

Prices come from the data set ionization-i1, radii from the data set covalent-radii of S13. `say` stops the drawing when a
printed number is not the measured one.
"""

import csv
import importlib.util
import math
import os
import re

import numpy as np
from chb.figlib import elements as el
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data")


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(DATA, "I1", name, "fetch.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _radii():
    with open(os.path.join(DATA, "S13", "covalent-radii", "extract", "radii.csv"), encoding="utf-8") as f:
        out = {r["symbol"]: float(r["radius_pm"]) for r in csv.DictReader(f) if not r["which"]}
    out["C"] = 76.0                                       # the value for a carbon atom with four neighbours
    for s, r in (("Tl", 145), ("Pb", 146), ("Bi", 148), ("Po", 140), ("At", 150), ("Rn", 150)):
        out.setdefault(s, float(r))                       # the same study, from the page wikipediacovalentradius2026
    return out


_data = _load("ionization-i1")
PRICE, NUMBER = _data.prices(), _data.numbers()           # kJ/mol: symbol to a list; the sums and the carbonates by name
RADIUS = _radii()                                         # pm
ION = {"Li": 90, "Na": 116, "Mg": 86, "Be": 59, "Al": 67.5, "B": 41, "Si": 54, "Ca": 114, "Zn": 88, "Sr": 132, "Ba": 149}

UP, DOWN = el.role("heat in"), el.role("heat out")
MARK, WRONG = "#0F6868", "#BE123C"
STICK, PALE = "#6B7280", "#F4F6F8"
METAL, HALF, OTHER = "#A9C3D9", "#F0CF7A", "#F6E3D3"      # metals, half-metals, non-metals
BASE, BOTH, ACID = "#8FB6D6", "#E3D7F0", "#F2B8A2"
SERIES = ("#1D4ED8", "#B45309", "#0D9488", "#86198F", "#BE123C")

GROUPS = (1, 2, 13, 14, 15, 16, 17, 18)
ROWS = {1: "H . . . . . . He", 2: "Li Be B C N O F Ne", 3: "Na Mg Al Si P S Cl Ar", 4: "K Ca Ga Ge As Se Br Kr",
        5: "Rb Sr In Sn Sb Te I Xe", 6: "Cs Ba Tl Pb Bi Po At Rn", 7: "Fr Ra Nh Fl Mc Lv Ts Og"}
SPOT = {s: (i, row) for row, line in ROWS.items() for i, s in enumerate(line.split()) if s != "."}
METALS = set("Li Be Na Mg Al K Ca Ga Rb Sr In Sn Cs Ba Tl Pb Bi Po Fr Ra".split())
HALVES = set("B Si Ge As Sb Te".split())


def ce(formula):
    """A formula as TeX math, for the figures have no mhchem: ce("SiF6^2-"), ce("N2")."""
    body, _, charge = formula.partition("^")
    body = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", body)
    for sign, tex in (("-", "{-}"), ("=", "{=}"), ("#", r"{\equiv}")):
        body = body.replace(sign, tex)
    return rf"\mathrm{{{body}}}" + (f"^{{{charge}}}" if charge else "")


def say(value, printed, digits=0, slack=None):
    """The printed number as TeX. It must be the rounded one."""
    slack = 0.51 * 10 ** -digits if slack is None else slack
    assert abs(value - printed) <= slack, (value, printed)
    return f"{printed:.{digits}f}"


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def box(c, x0, y0, x1, y1, fill=PALE, color="muted", width=0.6):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=fill, color=color, width=width)


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def words(c, x, y, text, pos="center", gap=0, **kw):
    c.text((x, y), text, pos=pos, gap=gap, **kw)


def cross(c, x0, y0, x1, y1, width=2.6):
    """Two lines over a wrong picture."""
    for a, b in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))):
        c.segment(a, b, color=WRONG, width=width)


def tick(c, x, y, s=0.17, color=MARK, width=2.4):
    """The mark of a right answer."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.75 * s), (x + 1.1 * s, y + 0.95 * s)], color=color, width=width)


class Map:
    """The main groups with the upper left corner of the square of hydrogen at (x, y). A gap stands between the groups 2 and 13."""

    def __init__(self, c, x, y, w, h, gap=0.35, first=1, last=6):
        self.c, self.x, self.y, self.w, self.h, self.gap, self.first, self.last = c, x, y, w, h, gap, first, last

    def at(self, place):
        """The centre of a square, by the symbol or by (column from 0 to 7, row)."""
        i, row = SPOT[place] if isinstance(place, str) else place
        return self.x + (i + 0.5) * self.w + (self.gap if i > 1 else 0), self.y - (row - self.first + 0.5) * self.h

    def edges(self, place):
        x, y = self.at(place)
        return x - self.w / 2, y - self.h / 2, x + self.w / 2, y + self.h / 2

    def square(self, place, fill="white", width=0.5, color="muted", word=None, up=0.0, **kw):
        rect(self.c, *self.edges(place), fill=fill, color=color, width=width)
        if word is None and isinstance(place, str):
            word = place
        if word:
            x, y = self.at(place)
            self.c.label((x, y + up), rf"\mathrm{{{word}}}", pos="center", gap=0, **kw)

    def all(self, fills=None, words=True, plain="white"):
        fills = fills or {}
        for s, (_, row) in SPOT.items():
            if self.first <= row <= self.last:
                self.square(s, fills.get(s, plain), word=None if words else "")

    def heads(self, rows=True, groups=True):
        if groups:
            for i, g in enumerate(GROUPS):
                row = 1 if i in (0, 7) else 2
                x, y = self.at((i, max(row, self.first)))
                self.c.label((x, y + self.h / 2), str(g), pos="above", size="footnotesize", color="mutedtext", tick=True, gap=2)
        if rows:
            for r in range(self.first, self.last + 1):
                x, y = self.at((0, r))
                self.c.label((x - self.w / 2, y), str(r), pos="left", size="footnotesize", color="mutedtext", tick=True, gap=3)

    def stair(self, color="ink", width=2.4):
        """The border between the metals and the others, from the left of boron to the bottom of the map."""
        pts = [(self.edges("B")[0], self.edges("B")[3])]
        for a in ("B", "Si", "As", "Te"):
            x0, y0, x1, _ = self.edges(a)
            pts += [(x0, y0), (x1, y0)]
        pts.append((self.edges("Po")[2], self.edges("Po")[1]))
        self.c.path(pts, color=color, width=width)


class Graph:
    """Axes in centimetres from (x0, y0) to (x1, y1) for the values x = a0..a1 and y = b0..b1."""

    def __init__(self, c, x0, y0, x1, y1, a, b):
        self.c, self.x0, self.y0, self.x1, self.y1, self.a, self.b = c, x0, y0, x1, y1, a, b

    def p(self, u, v):
        return (self.x0 + (u - self.a[0]) / (self.a[1] - self.a[0]) * (self.x1 - self.x0),
                self.y0 + (v - self.b[0]) / (self.b[1] - self.b[0]) * (self.y1 - self.y0))

    def frame(self, xs=(), ys=(), xlabels=None, ylabels=None, grid=True, xname="", yname=""):
        """The two axes with their ticks. The names of the axes are words: under the right end, and over the upper end."""
        c = self.c
        c.segment((self.x0, self.y0), (self.x1, self.y0), width=0.7)
        c.segment((self.x0, self.y0), (self.x0, self.y1), width=0.7)
        for i, u in enumerate(xs):
            x, _ = self.p(u, self.b[0])
            c.segment((x, self.y0), (x, self.y0 - 0.1), width=0.7)
            c.label((x, self.y0 - 0.1), xlabels[i] if xlabels else str(u), pos="below", size="footnotesize", gap=2, tick=True)
        for i, v in enumerate(ys):
            _, y = self.p(self.a[0], v)
            if grid and y > self.y0 + 0.01:
                c.segment((self.x0, y), (self.x1, y), color="light", width=0.5)
            c.segment((self.x0, y), (self.x0 - 0.1, y), width=0.7)
            c.label((self.x0 - 0.1, y), ylabels[i] if ylabels else str(v), pos="left", size="footnotesize", gap=2, tick=True)
        if xname:
            words(c, self.x1, self.y0 - 0.72, xname, pos="left")
        if yname:
            words(c, self.x0 - 0.1, self.y1 + 0.3, yname, pos="right")

    def line(self, pts, color="ink", width=1.6, dash="solid"):
        self.c.path([self.p(*q) for q in pts], color=color, width=width, dash=dash)

    def dot(self, u, v, color="ink", r=0.085, shape="disc", hollow=False):
        x, y = self.p(u, v)
        mark(self.c, x, y, color, r, shape, hollow)
        return x, y

    def ring(self, u, v, color=WRONG, r=0.23):
        self.c.circle(self.p(u, v), r, color=color, width=1.6)


def mark(c, x, y, color="ink", r=0.085, shape="disc", hollow=False):
    fill = "white" if hollow else color
    if shape == "disc":
        c.circle((x, y), r, fill=fill, color=color, width=1.0)
    else:
        n = {"triangle": 3, "square": 4, "diamond": 4}[shape]
        t0 = {"triangle": 90, "square": 45, "diamond": 90}[shape]
        c.polygon([(x + 1.35 * r * math.cos(math.radians(t0 + 360 * k / n)), y + 1.35 * r * math.sin(math.radians(t0 + 360 * k / n)))
                   for k in range(n)], fill=fill, color=color, width=1.0)


def seen(p, turn=24, tilt=17):
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = p
    x, z = x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)
    return np.array([x, y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)])


def balls(c, at, k, atoms, turn=24, tilt=17, letters=True):
    """Balls [(place, symbol, radius)] around the point `at`, from back to front. k is the length of one unit in cm."""
    q = sorted(((seen(p, turn, tilt), s, r) for p, s, r in atoms), key=lambda t: t[0][2])
    low, high = q[0][0][2], q[-1][0][2]
    for v, s, r in q:
        place = np.array(at) + k * v[:2]
        far = 0.35 * (high - v[2]) / (high - low) if high > low else 0
        c.circle(place, k * r, fill=tint(el.colour(s), far), color="ink", width=0.6)
        if letters and far < 0.3:
            el.atom(c, place, s, r=k * r, show="symbol")
