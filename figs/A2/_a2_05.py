"""Shared by the figures of A2, Chapter 5: the measured curves, liquids as thin films, small formulas, and balls with springs.

A measured curve comes from a file of data/A2/chemotion-ir/extract (JCAMP-DX, as the collection Chemotion gives it, with the range cut).
A film is computed from the measured numbers of data/A2/liquid-films/extract/films.csv: T = exp(-4 pi k v d), with the reflection left out.
The trace has the colour of the witness, and all other things in a figure with a spectrum are ink or grey.
"""

import csv
import math
import os
import re

import numpy as np
from _a2 import GREY, INFRARED, STRUT, page, tint
from _a2_spectra import Sheet

from chb.figlib import BACK, FILL, FULL
from chb.figlib import physics as ph

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
INK, SMALL, WIDTH = "ink", "footnotesize", 2.54 * FULL


def record(name):
    """The curve of a file of the collection, as the wavenumbers and the share of the light that is left."""
    head, ys, on = {}, [], False
    with open(os.path.join(ROOT, "data", "A2", "chemotion-ir", "extract", name + ".dx"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("##"):
                key, _, value = line[2:].partition("=")
                head[key], on = value, key == "XYDATA"
            elif on:
                ys += [int(t) for t in re.findall(r"[+-]\d+", line)]
    assert len(ys) == int(head["NPOINTS"])
    x = np.linspace(float(head["FIRSTX"]), float(head["LASTX"]), len(ys))
    return x, np.array(ys) * float(head["YFACTOR"])


def film(name, micrometres):
    """The share of the light that a film of a liquid leaves, computed from its measured k."""
    with open(os.path.join(ROOT, "data", "A2", "liquid-films", "extract", "films.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    x = np.array([float(r["wavenumber_per_cm"]) for r in rows])
    k = np.array([float(r["k_" + name]) for r in rows])
    return x, np.exp(-4 * math.pi * np.maximum(k, 0) * x * micrometres * 1e-4)


def invented(bands, left, right, n=900):
    """A curve from a list of bands (wavenumber, depth, width)."""
    v = np.unique(np.concatenate([np.linspace(right, left, n), *(np.linspace(a - 4 * w, a + 4 * w, 60) for a, _, w in bands)]))
    v = v[(v >= right) & (v <= left)]
    light = np.ones_like(v)
    for a, depth, w in bands:
        light *= 1 - depth / (1 + ((v - a) / (w / 2)) ** 2) ** 1.5
    return v, light


class Curve(Sheet):
    """A spectrum in a box. Without `scale` it is stretched, so that its highest point and its deepest valley fill the box; scale=(low, high)
    gives the two values of the light at the bottom and at the top. floor is the free part of the box under the curve, for labels. at(v) is the place of the curve at a wavenumber."""

    def __init__(self, c, box, data, left, right, ticks=(), axis="", scale=None, colour=INFRARED, width=1.0, base=True, floor=0.05, **kw):
        self.floor = floor
        x, y = data
        on = (x >= right) & (x <= left)
        x, y = x[on], y[on]
        order = np.argsort(-x)
        self.vx, self.vy = x[order], y[order]
        self.low, self.high = scale or (float(self.vy.min()), float(self.vy.max()))
        if base:
            super().__init__(c, box, left, right, "infrared", ticks, axis, colour, mark=False, **kw)
        else:
            self.c, self.box, self.left, self.right, self.who, self.colour = c, box, left, right, "infrared", colour
        c.path([(self.x(a), self.light(b)) for a, b in zip(self.vx, self.vy, strict=True)], color=colour, width=width)

    def light(self, t):
        return self.y(self.floor + (0.93 - self.floor) * (t - self.low) / (self.high - self.low))

    def at(self, v):
        return self.x(v), self.light(float(np.interp(-v, -self.vx, self.vy)))

    def deepest(self, a, b):
        """The wavenumber of the deepest point between a and b."""
        on = (self.vx >= min(a, b)) & (self.vx <= max(a, b))
        return float(self.vx[on][np.argmin(self.vy[on])])

    def under(self, v, words, gap=3, near=12, **kw):
        """Words under a valley, whose bottom is looked for within `near`."""
        v = self.deepest(v - near, v + near)
        self.c.text(self.at(v), STRUT + words, pos="below", gap=gap, size=SMALL, **kw)


def text(c, x, y, words, color=INK, pos="center", **kw):
    kw.setdefault("size", SMALL)
    c.text((x, y), STRUT + words, pos=pos, color=color, **kw)


def shade(c, x0, x1, y0, y1, k=0.86):
    """A strip of light grey behind a curve."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=tint(GREY, k), layer=BACK)


def frame(c, x0, x1, y0, y1, color=INK, width=1.0, dash="solid", fill=None):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, dash=dash, **({"fill": fill} if fill else {}))


# ------------------------------------------------------------------------------------------------ balls and springs
SIZE = {"H": 0.22, "Cl": 0.36, "D": 0.26, "C": 0.34, "N": 0.33, "O": 0.36}
FACE = {"H": ("white", "ink"), "Cl": ("#15803D", "white"), "D": ("white", "ink"), "C": ("#4B5563", "white"), "N": ("#1D4ED8", "white"), "O": ("#BE123C", "white")}


def ball(c, x, y, who, r=None, words=True):
    r = r or SIZE[who]
    fill, ink = FACE[who]
    c.circle((x, y), r, n=60, color="ink", fill=fill, width=0.8)
    if words:
        c.text((x, y), who, color=ink, size="scriptsize" if r < 0.2 else SMALL, gap=0)
    return r


def spring(c, x0, x1, y, stiff, coils=7, color=INK):
    """A spring from x0 to x1. Its line is thicker when it is stiffer: 1 point for 500 N/m."""
    n, w = 2 * coils, 0.26
    lead = 0.06 * (x1 - x0)
    pts = [(x0, y), (x0 + lead, y)]
    pts += [(x0 + lead + (i + 0.5) * (x1 - x0 - 2 * lead) / n, y + (w / 2 if i % 2 == 0 else -w / 2)) for i in range(n)]
    c.path([*pts, (x1 - lead, y), (x1, y)], color=color, width=stiff / 500)


def pencil(k, m):
    """The wavenumber of a spring of k N/m and a reduced mass of m u, as in the text: 130.28 times the root."""
    return 130.28 * math.sqrt(k / m)


MASS = {"H": 1.008, "D": 2.014, "C": 12.000, "N": 14.003, "O": 15.995}
reduced = lambda a, b: MASS[a] * MASS[b] / (MASS[a] + MASS[b])


# ------------------------------------------------------------------------------------------------ small formulas
def formula(c, at, atoms, bonds, unit=0.62, width=1.0, color=INK, size=SMALL):
    """A small formula. atoms are (x, y) or (x, y, "letters") in bond lengths, bonds (a, b) or (a, b, 2) or (a, b, 3) with a last number for the
    side of the second line (+1, -1, or 0 for both sides). Gives the places of the atoms."""
    p = [np.array([at[0] + unit * a[0], at[1] + unit * a[1]]) for a in atoms]
    free = [0.0 if len(a) == 2 else 0.2 if len(a) == 3 else a[3] for a in atoms]
    for b in bonds:
        i, j, order, side = (*b, 1, 0)[:4] if len(b) < 4 else b
        if len(b) == 3:
            side = 0
        u = (p[j] - p[i]) / np.linalg.norm(p[j] - p[i])
        n = np.array([-u[1], u[0]])
        q, r = p[i] + free[i] * u, p[j] - free[j] * u
        if order == 1:
            c.segment(q, r, color=color, width=width)
        elif order == 2 and side == 0:
            for s in (-0.045, 0.045):
                c.segment(q + s * n, r + s * n, color=color, width=width)
        elif order == 2:
            c.segment(q, r, color=color, width=width)
            c.segment(q + 0.1 * side * n + 0.08 * u, r + 0.1 * side * n - 0.08 * u, color=color, width=width)
        else:
            for s in (-0.085, 0, 0.085):
                c.segment(q + s * n, r + s * n, color=color, width=width)
    for a, q in zip(atoms, p, strict=True):
        if len(a) > 2:
            c.text(tuple(q), a[2], size=size, color=color, gap=0)
    return p


RING = [(math.sin(math.radians(60 * k)), math.cos(math.radians(60 * k))) for k in range(6)]          # 0 at the top, then as a clock


def benzene(c, at, unit=0.62, first=0, **kw):
    """A benzene ring with its middle at `at`. Gives the places of its six atoms, the first at the top, as a clock goes."""
    return formula(c, at, RING, [(k, (k + 1) % 6, 2 if (k + first) % 2 == 0 else 1, -1) for k in range(6)], unit=unit, **kw)


__all__ = ["BACK", "FILL", "FULL", "GREY", "INFRARED", "INK", "RING", "ROOT", "SIZE", "SMALL", "STRUT", "Curve", "Sheet", "WIDTH", "ball", "benzene", "film",
           "formula", "frame", "invented", "math", "np", "page", "pencil", "ph", "record", "reduced", "shade", "spring", "text", "tint"]
