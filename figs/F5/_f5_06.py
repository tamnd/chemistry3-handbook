"""Shared by the figures of F5, Chapter 6: a plot in centimetres, the shapes of peaks, and areas from strips.

The numbers in the pictures do not come from the Go program. They are computed here once more, with numpy, so that a picture and
a listing are two ways to the same answer. A signal is dark, a floor or a limit that somebody chose is blue, the true floor is
dashed and grey, and what is lost or wrong is orange and has a word beside it.
"""

import csv
import math
import os

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

from chb.figlib import BACK, FILL, FULL, figure

FINE = "footnotesize"
PAPER, PITCH, INK = "#F6F4EE", 0.19, "ink"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ROOT2PI = math.sqrt(2 * math.pi)
TEX = {"{": r"\{", "}": r"\}", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$", "&": r"\&", "\\": r"\textbackslash{}",
       '"': r"\char34{}", "'": r"\char39{}", "-": r"\char45{}", "^": r"\char94{}", "~": r"\char126{}"}


# ------------------------------------------------------------------------------------------------ shapes and areas
def bell(h=1.0, top=0.0, w=1.0):
    return lambda x: h * np.exp(-(((np.asarray(x, float) - top) / w) ** 2) / 2)


def tailed(area, place, w, t):
    """A bell with this area, in which each part comes later by a waiting time that falls off with t."""
    def one(x):
        return area / (2 * t) * math.exp(w * w / (2 * t * t) - (x - place) / t) * math.erfc((w / t - (x - place) / w) / math.sqrt(2))
    return lambda x: np.array([one(v) for v in np.asarray(x, float).ravel()]).reshape(np.shape(x)) if np.ndim(x) else one(float(x))


def add(*parts):
    return lambda x: sum(p(x) for p in parts)


def level(h):
    return lambda x: np.zeros_like(np.asarray(x, float)) + h


def line(x1, y1, x2, y2):
    return lambda x: y1 + (y2 - y1) / (x2 - x1) * (np.asarray(x, float) - x1)


def strips(x, y):
    """The sum of the strips under the readings."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    return float(((x[1:] - x[:-1]) * (y[1:] + y[:-1]) / 2).sum())


def area(f, a, b, floor=None, n=6000):
    x = np.linspace(a, b, n + 1)
    return strips(x, f(x) - (floor(x) if floor else 0))


def inside(a, b):
    """The share of a bell between two places in units of its width."""
    return 50 * (math.erf(b / math.sqrt(2)) - math.erf(a / math.sqrt(2)))


def valley(f, a, b, n=20000):
    """The place of the lowest value between two tops, or None."""
    x = np.linspace(a, b, n + 1)
    k = int(np.argmin(f(x)))
    return None if k in (0, n) else float(x[k])


def halves(f, a, b, share=0.1, n=60000):
    """The top, its height, and the two places where the signal is at a share of the height."""
    x = np.linspace(a, b, n + 1)
    y = f(x)
    k = int(np.argmax(y))
    high = np.nonzero(y >= share * y[k])[0]
    return float(x[k]), float(y[k]), float(x[high[0]]), float(x[high[-1]])


def record(name):
    """One file of data/F5/liquid-chromatogram: minutes and counts."""
    with open(os.path.join(ROOT, "data", "F5", "liquid-chromatogram", "extract", name + ".csv"), encoding="utf-8") as f:
        rows = [[float(v) for v in r] for r in list(csv.reader(f))[1:]]
    return np.array(rows).T


# ------------------------------------------------------------------------------------------------ the plot
class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, box, xs, ys):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.box
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx="{:g}", fy="{:g}", grid=False, left=True):
        x0, y0, x1, y1 = self.box
        c = self.c
        for y in yticks:
            v = self.at(0, y)[1]
            if grid:
                c.segment((x0, v), (x1, v), color="light", width=0.4, layer=BACK)
            c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
            c.text((x0 - 0.16, v), number(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.at(x, 0)[0]
            c.segment((u, y0 - 0.09), (u, y0), color=INK, width=0.6)
            c.text((u, y0 - 0.32), STRUT + number(x, fx), size=FINE, tick=True)
        c.path([(x0, y1), (x0, y0), (x1, y0)] if left else [(x0, y0), (x1, y0)], color=INK, width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - (0.78 if xticks else 0.3)), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + ylabel, pos="right", gap=0)

    def grid_of(self, f, a=None, b=None, n=220):
        a, b = self.xs[0] if a is None else a, self.xs[1] if b is None else b
        x = np.linspace(a, b, n + 1)
        return x, np.clip(f(x), *self.ys)

    def curve(self, f, a=None, b=None, color=INK, width=1.3, dash="solid", n=220):
        x, y = self.grid_of(f, a, b, n)
        raw = f(x)
        keep = np.abs(raw - y) < 1e-9
        pts = [self.at(u, v) for u, v, k in zip(x, y, keep, strict=True) if k]
        self.c.path(pts, color=color, width=width, dash=dash)

    def points(self, xs, ys, color=INK, width=1.0, dash="solid"):
        self.c.path([self.at(u, v) for u, v in zip(xs, ys, strict=True)], color=color, width=width, dash=dash)

    def fill(self, f, g=None, a=None, b=None, color=RAW, k=0.75, n=160):
        """The room between two curves, or between a curve and zero."""
        x, y = self.grid_of(f, a, b, n)
        z = self.grid_of(g, a, b, n)[1] if g else np.zeros_like(x) + max(0, self.ys[0])
        self.c.path([self.at(u, v) for u, v in zip(x, y, strict=True)] + [self.at(u, v) for u, v in zip(x[::-1], z[::-1], strict=True)],
                    closed=True, color=None, fill=tint(color, k), layer=FILL)

    def dots(self, xs, ys, r=1.5, color=INK, hollow=False):
        for u, v in zip(xs, ys, strict=True):
            self.c.point(self.at(u, v), color=color, r=r, hollow=hollow)

    def upright(self, x, y0, y1, color=CHOSEN, width=1.1, dash="solid"):
        self.c.segment(self.at(x, y0), self.at(x, y1), color=color, width=width, dash=dash)

    def level(self, y, a, b, color=CHOSEN, width=1.1, dash="solid"):
        self.c.segment(self.at(a, y), self.at(b, y), color=color, width=width, dash=dash)

    def text(self, x, y, words, color=INK, pos="center", **kw):
        kw.setdefault("gap", 0)
        self.c.text(self.at(x, y), STRUT + words, color=color, pos=pos, **kw)

    def show(self, words, start, x, y, color="muted", pos="center", **kw):
        """Words at `start` (data) with a thin line to the thing at (x, y) that they name."""
        self.c.segment(self.at(*start), self.at(x, y), color=color, width=0.7)
        self.text(*start, words, pos=pos, **{"gap": 1.5, "color": INK, **kw})


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def pct(v, digits=1):
    return number(v, "{:." + str(digits) + "f}") + r"~\%"


# ------------------------------------------------------------------------------------------------ small things
def tt(words):
    return STRUT + r"\texttt{" + "".join(TEX.get(ch, ch) for ch in words) + "}"


def row(c, x, y, words, color=INK, size=""):
    """Code that begins at x, one character in each cell."""
    for k, ch in enumerate(words):
        if ch != " ":
            c.text((x + (k + 0.5) * PITCH, y), tt(ch), color=color, size=size)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def cross(c, x, y, r=0.17, color=BAD):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=2.0)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=2.0)


def tick(c, x, y, r=0.17, color=GOOD):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + 1.1 * r, y + r)], color=color, width=2.0)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the middle of the first one."""
    kw.setdefault("pos", "right")
    for k, words in enumerate(texts):
        c.text((x, y - k * step), STRUT + words, gap=0, **kw)


def letter(c, x, y, words, color=INK):
    c.text((x, y), STRUT + r"\textbf{" + words + "}", color=color)


SMALL_ONE, LARGE_ONE = bell(2, 10, 0.2), tailed(16.337, 7.6, 0.2, 0.6)     # the pair of the opening, in mV and min
assert abs(area(bell(), -8, 8) - ROOT2PI) < 1e-6 and abs(area(tailed(1, 0, 1, 2), -8, 60) - 1) < 1e-5
assert abs(LARGE_ONE(9.2) - 2) < 0.002

__all__ = ["BACK", "BAD", "CHOSEN", "FILL", "FINE", "FULL", "GOOD", "INK", "LARGE_ONE", "LOST", "PAPER", "PITCH", "RAW", "ROOT2PI", "SMALL_ONE", "STRUT",
           "Plot", "add", "area", "bell", "card", "cross", "figure", "halves", "inside", "letter", "level", "line", "lines", "math", "np", "number", "page",
           "pct", "record", "row", "strips", "tailed", "tick", "tint", "tt", "valley"]
