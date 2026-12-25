"""Shared by the figures of P5, Chapter 10: the axes of a graph, words, tables, and the shapes of a line.

    say(c, 6.7, 3, ["two lines", "of words"])                words, the first line at the height 3
    g = Graph(c, (1.4, 1.0, 13, 6), (2.8, 5.9), (0, 100))    the frame of a graph; g.x(v) and g.y(v) are places on the page
    voigt(x, motion, meetings)                               a line with the area 1 that has both widths, in 1/cm
    depth(p, x)                                              the share of the light that the line R(7) takes at p kilopascals
    seen(ys, step, machine)                                  what a machine with a window of the shape of Gauss makes of a curve

The hero of the chapter is the line R(7) of the third step of carbon monoxide at 6377.4 1/cm. Its growth with the pressure is measured
(data/P5/co-widths-2002), its area comes from the list of ExoMol, and the way of 80 cm is that of the measurement of 2002.
"""

import csv
import math
import os

import numpy as np
from _p5 import GREY, RIGHT, SHAKE, STRUT, WRONG, cross, hook, page, says
from _p5_numbers import C, K, gauss, lorentz, width_of_life, width_of_motion

from chb.figlib import FULL, figure, tint

W = 2.54 * FULL
INK, SOFT, GRID = "ink", "#D1D5DB", "#E5E7EB"
FLY, MEET, LIFE, TOOL = "#1D4ED8", "#B45309", "#0F766E", "#57606B"      # the four reasons; a letter or the kind of line repeats the colour
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P5")

with open(os.path.join(ROOT, "co-widths-2002", "extract", "widths.csv"), encoding="utf-8") as _f:
    LINES = {r["line"]: r for r in csv.DictReader(_f)}
PLACE = {k: 1e7 / float(r["wavelength_nm"]) for k, r in LINES.items()}                       # 1/cm
PER_KPA = {k: float(r["width_pm_per_kpa"]) * 1e-10 * PLACE[k] ** 2 for k, r in LINES.items()}   # 1/cm for one kilopascal
PER_ATM = {k: 101.325 * v for k, v in PER_KPA.items()}
WARM, AREA7 = 295.15, 2.043e-23                                                             # 22 degrees; the area of R(7) in cm for one molecule
MOTION7 = width_of_motion(PLACE["R7"], 27.995, WARM)
WAY = 80.0                                                                                  # cm
assert round(PLACE["R7"], 1) == 6377.4 and round(PER_ATM["R7"], 3) == 0.130 and round(MOTION7, 4) == 0.0148


# ---------------------------------------------------------------------------------------------- shapes
def _table(n=32):
    m = 2 * n
    big = math.sqrt(n / math.sqrt(2))
    t = big * np.tan(np.arange(-m + 1, m) * math.pi / m / 2)
    f = np.concatenate([[0], np.exp(-t ** 2) * (big ** 2 + t ** 2)])
    return big, np.flipud(np.real(np.fft.fft(np.fft.fftshift(f)))[1:n + 1] / (2 * m))


_L, _A = _table()


def voigt(x, motion, meetings):
    """Both widths in one line of the area 1: the method of Weideman (1994)."""
    s = motion / math.sqrt(8 * math.log(2))
    z = (np.asarray(x, float) + 0.5j * meetings) / (s * math.sqrt(2))
    w = 2 * np.polyval(_A, (_L + 1j * z) / (_L - 1j * z)) / (_L - 1j * z) ** 2 + 1 / math.sqrt(math.pi) / (_L - 1j * z)
    return w.real / (s * math.sqrt(2 * math.pi))


def crowd(p):
    """Molecules in a cubic centimetre at p kilopascals."""
    return p * 1000 / (K * WARM) * 1e-6


def depth(p, x):
    """The share of the light that the line R(7) takes at the distance x from its middle, in the pure gas at p kilopascals."""
    return 1 - np.exp(-AREA7 * crowd(p) * WAY * voigt(x, MOTION7, PER_KPA["R7"] * p))


def seen(ys, step, machine):
    """What a machine makes of a curve on an even grid. The window has the shape of Gauss and this full width at half height."""
    n = int(2.5 * machine / step) + 1
    w = np.array([gauss(k * step, 0, machine) for k in range(-n, n + 1)])
    return np.convolve(np.pad(ys, n, mode="edge"), w / w.sum(), mode="valid")


def full_width(xs, ys):
    """The full width at half height of a line with its top in the middle of the grid."""
    top = max(ys)
    inside = [x for x, y in zip(xs, ys, strict=True) if y >= top / 2]
    return inside[-1] - inside[0]


for _p, _d in ((133.3, 0.18), (27, 0.16)):
    assert abs(float(depth(_p, 0.0)) - _d) < 0.006
_x = np.linspace(-3, 3, 6001)
assert abs(float(voigt(_x, 0.0148, 0.02).sum()) * 0.001 - 1) < 0.004


# ---------------------------------------------------------------------------------------------- words, frames and tables
def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), line if line.startswith("$") else STRUT + line, pos=pos, gap=0, color=color, size=size)


def bold(words):
    return rf"\textbf{{{words}}}"


def frame(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, dash="solid", r=0.09):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash)


def rect(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, **kw)


def table(c, x0, top, widths, rows, h=0.6, head=1, lead=0.4, align=None, inks=None):
    """A table from the height top down. A cell is a string or a list of lines, and h is the height of a row or a list of heights. align has l, r
    or c for each column, and inks a colour for each column. Gives the middle of each row."""
    hs, y, mids = [h] * len(rows) if isinstance(h, int | float) else h, top, []
    x1, align, inks = x0 + sum(widths), align or "l" * len(widths), inks or [INK] * len(widths)
    for k, (row, hh) in enumerate(zip(rows, hs, strict=True)):
        if k < head:
            rect(c, x0, y - hh, x1, y, None, "#F1F3F6", 0)
        x, mid = x0, y - hh / 2
        for w, cell, a, ink in zip(widths, row, align, inks, strict=True):
            cell = [cell] if isinstance(cell, str) else cell
            if cell and cell[0]:
                p, side = {"l": (x + 0.12, "right"), "r": (x + w - 0.15, "left"), "c": (x + w / 2, "center")}[a]
                say(c, p, mid + lead * (len(cell) - 1) / 2, cell, pos=side, lead=lead, color=ink)
            x += w
        y -= hh
        mids.append(mid)
        c.segment((x0, y), (x1, y), color=SOFT, width=0.7)
    return mids


class Graph:
    """A frame for a graph: rect is (x0, y0, x1, y1) in centimetres, xs and ys are the ranges of the two axes."""

    def __init__(self, c, rect, xs, ys):
        self.c, self.r, self.xs, self.ys = c, rect, xs, ys

    def x(self, v):
        return self.r[0] + (self.r[2] - self.r[0]) * (v - self.xs[0]) / (self.xs[1] - self.xs[0])

    def y(self, v):
        return self.r[1] + (self.r[3] - self.r[1]) * (v - self.ys[0]) / (self.ys[1] - self.ys[0])

    def at(self, points):
        return [(self.x(a), self.y(b)) for a, b in points]

    def frame(self, yticks=(), xticks=(), grid=True, low=0.33):
        """The two axes. A tick is a number, or a pair of the number and its word."""
        c, (x0, y0, x1, y1) = self.c, self.r
        for t in yticks:
            v, w = t if isinstance(t, tuple) else (t, f"{t:,}")
            if grid:
                c.segment((x0, self.y(v)), (x1, self.y(v)), color=GRID, width=0.6)
            c.segment((x0 - 0.08, self.y(v)), (x0, self.y(v)), color=GREY, width=1.0)
            say(c, x0 - 0.15, self.y(v), w, pos="left", color=GREY)
        for t in xticks:
            v, w = t if isinstance(t, tuple) else (t, f"{t:,}")
            c.segment((self.x(v), y0 - 0.08), (self.x(v), y0), color=GREY, width=1.0)
            say(c, self.x(v), y0 - low, w, color=GREY)
        c.segment((x0, y0), (x1, y0), color=GREY, width=1.1)
        c.segment((x0, y0), (x0, y1), color=GREY, width=1.1)

    def names(self, x="", y="", low=0.78):
        """The names of the axes: x under the axis at its right end, y over the axis at its left end."""
        if x:
            say(self.c, self.r[2], self.r[1] - low, x, pos="left", color=GREY)
        if y:
            say(self.c, self.r[0] - 0.1, self.r[3] + 0.3, y, pos="right", color=GREY)

    def area(self, points, color, light=0.75, width=0.0):
        """The area between a line and the lower axis."""
        a, b = self.x(points[0][0]), self.x(points[-1][0])
        self.c.polygon([(a, self.r[1]), *self.at(points), (b, self.r[1])], fill=tint(color, light), color=color, width=width)

    def line(self, points, color=INK, width=1.5, dash="solid"):
        self.c.path(self.at(points), color=color, width=width, dash=dash)

    def rule(self, v, color, y=None, dash="solid", width=1.3):
        """An upright line at the value v, up to the value y of the other axis."""
        self.c.segment((self.x(v), self.r[1]), (self.x(v), self.r[3] if y is None else self.y(y)), color=color, width=width, dash=dash)

    def dot(self, a, b, r=0.09, color=INK, full=True):
        self.c.circle((self.x(a), self.y(b)), r, n=24, color=color, fill=color if full else "white", width=1.2)
