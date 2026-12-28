"""Shared by the figures of Chapter 9 of P10: a page and a plot in centimetres, tables, atoms with and without a mark, a leaf, a plant in a glass, a flag.

A common atom is grey. A marked atom that clicks is blue with a ring around it, because all marks of this chapter that are drawn send out electrons.
A stable mark is green with a ring. Measured points are filled, invented ones are open rings, and a curve of a model has the word "model" beside it.
"""

import importlib.util
import math
import os

import numpy as np
from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

HERE = os.path.dirname(os.path.abspath(__file__))
INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
BELL, SILENT, GREEN, WARM, BAD, EARTH, WATER = "#1D4ED8", "#0F766E", "#15803D", "#B45309", "#B91C1C", "#7C5A3A", "#0E7490"
STRUT = r"\strut "                       # keeps the words of a row on one line
FINE = "footnotesize"
AXIS = "ink"


def _load(folder):
    """The program of a data folder of P10, so that a figure and a number in the text come from one place."""
    spec = importlib.util.spec_from_file_location(folder.replace("-", "_"), os.path.join(HERE, "..", "..", "data", "P10", folder, "fetch.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pools, marks = _load("pools-model"), _load("tracer-marks")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    more.setdefault("gap", 0)
    c.text((x, y), STRUT + text, pos=pos, color=color, **more)


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, frame, xs, ys):
        self.c, self.frame, self.xs, self.ys = c, frame, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx="{:g}", fy="{:g}", left=True, zero=False, bottom=True):
        x0, y0, x1, y1 = self.frame
        c = self.c
        for y in yticks:
            v = self.at(0, y)[1]
            c.segment((x0 - 0.09, v), (x0, v), color=AXIS, width=0.6)
            c.text((x0 - 0.16, v), number(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.at(x, 0)[0]
            c.segment((u, y0 - 0.09), (u, y0), color=AXIS, width=0.6)
            c.text((u, y0 - 0.32), STRUT + number(x, fx), size=FINE, tick=True)
        if zero:
            c.segment(self.at(self.xs[0], 0), self.at(self.xs[1], 0), color=GREY, width=0.5, layer=BACK)
        if left:
            c.segment((x0, y0), (x0, y1), color=AXIS, width=0.8)
        if bottom:
            c.segment((x0, y0), (x1, y0), color=AXIS, width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - (0.78 if xticks else 0.3)), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + ylabel, pos="right", gap=0)

    def curve(self, f, a=None, b=None, color=INK, width=1.2, dash="solid", n=400):
        x = np.linspace(self.xs[0] if a is None else a, self.xs[1] if b is None else b, n + 1)
        self.points(x, f(x), color, width, dash)

    def points(self, xs, ys, color=INK, width=1.0, dash="solid", **kw):
        ys = np.clip(np.asarray(ys, float), *self.ys)
        self.c.path([self.at(u, v) for u, v in zip(xs, ys, strict=True)], color=color, width=width, dash=dash, **kw)

    def dots(self, xs, ys, r=1.5, color=INK, hollow=False):
        for u, v in zip(xs, ys, strict=True):
            self.c.point(self.at(u, v), color=color, r=r, hollow=hollow)

    def upright(self, x, y0=None, y1=None, color=GREY, width=1.0, dash="dashed"):
        self.c.segment(self.at(x, self.ys[0] if y0 is None else y0), self.at(x, self.ys[1] if y1 is None else y1), color=color, width=width, dash=dash)

    def level(self, y, a=None, b=None, color=GREY, width=1.0, dash="dashed"):
        self.c.segment(self.at(self.xs[0] if a is None else a, y), self.at(self.xs[1] if b is None else b, y), color=color, width=width, dash=dash)

    def room(self, a, b, color=GREY, k=0.9):
        """A pale stripe from a to b behind the plot."""
        x0, x1 = self.at(a, 0)[0], self.at(b, 0)[0]
        self.c.polygon([(x0, self.frame[1]), (x1, self.frame[1]), (x1, self.frame[3]), (x0, self.frame[3])], fill=tint(color, k), color=None, layer=BACK)

    def text(self, x, y, words, color=INK, pos="center", **kw):
        kw.setdefault("gap", 0)
        self.c.text(self.at(x, y), STRUT + words, color=color, pos=pos, **kw)

    def show(self, words, start, x, y, color="muted", pos="center", **kw):
        """Words at `start` (data) with a thin line to the thing at (x, y) that they name."""
        self.c.segment(self.at(*start), self.at(x, y), color=color, width=0.7)
        self.text(*start, words, pos=pos, **{"gap": 1.5, "color": INK, **kw})


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the left end of the first one."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def way(c, p, q, color=INK, width=1.4, **kw):
    """An arrow from p to q."""
    c.arrow(p, q, color=color, width=width, **kw)


def wavy(c, p, q, color=GREY, width=1.3, amp=0.09, turns=4):
    """A wavy arrow: a step without light."""
    (x0, y0), (x1, y1) = p, q
    long = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    end = max(0.0, long - 0.28)
    pts = [(x0 + ux * s - uy * amp * math.sin(2 * math.pi * turns * s / end), y0 + uy * s + ux * amp * math.sin(2 * math.pi * turns * s / end)) for s in np.linspace(0, end, 90)]
    c.path(pts, color=color, width=width)
    c.arrow((x0 + ux * end, y0 + uy * end), q, color=color, width=width)


def atom(c, x, y, r=0.12, marked=False, color=BELL, layer=MARK):
    """An atom. A marked one has a colour and a ring."""
    if marked:
        c.circle((x, y), 1.75 * r, color=color, fill=tint(color, 0.8), width=0.9, layer=layer)
    c.circle((x, y), r, color=color if marked else GREY, fill=color if marked else tint(GREY, 0.55), width=0.7, layer=layer)


def leaf(c, x, y, long=1.6, wide=0.5, turn=0.0, color=GREEN, fill=None, vein=True):
    """A leaf from its stalk at (x, y) in the direction `turn` (degrees)."""
    a = math.radians(turn)
    t = np.linspace(0, 1, 40)
    half = wide * np.sin(np.pi * t ** 0.8)
    pts = [(u * long, h) for u, h in zip(t, half, strict=True)] + [(u * long, -h) for u, h in zip(t[::-1], half[::-1], strict=True)]
    c.polygon([(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in pts], fill=fill or tint(color, 0.8), color=color, width=1.1, layer=FILL)
    if vein:
        c.segment((x, y), (x + 0.92 * long * math.cos(a), y + 0.92 * long * math.sin(a)), color=color, width=0.8, layer=FILL)


def glass(c, x0, y0, x1, y1, level):
    """An open glass with water up to `level`."""
    c.polygon([(x0, y0), (x1, y0), (x1, level), (x0, level)], fill=tint(WATER, 0.86), color=None, layer=BACK)
    c.segment((x0, level), (x1, level), color=WATER, width=0.8, layer=BACK)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color=INK, width=1.6)


def flag(c, x, y, s=0.55, color=BELL, letter=""):
    """A flag on a pole. (x, y) is the foot."""
    c.segment((x, y), (x, y + 1.7 * s), color=INK, width=1.2)
    c.polygon([(x, y + 1.7 * s), (x + s, y + 1.4 * s), (x, y + 1.05 * s)], fill=color, color=None, layer=MARK)
    if letter:
        words(c, x + 1.1 * s, y + 1.4 * s, letter, pos="right", color=color)


def ring(c, x, y, r=0.5, fill="white", color=INK, sides=6, first=0.0):
    """A molecule as a sign: a polygon."""
    pts = [(x + r * math.cos(first + 2 * math.pi * k / sides), y + r * math.sin(first + 2 * math.pi * k / sides)) for k in range(sides)]
    c.polygon(pts, fill=fill, color=color, width=1.4, layer=FILL)
    return pts


def grid(c, xs, top, heads, rows, step, first=0.95, colors=None, gap=0.46, right=13.4):
    """A table. xs are the left ends of the columns, rows are tuples of cells, and a cell is a string or a tuple of lines."""
    for x, s in zip(xs, heads, strict=True):
        words(c, x, top, "\\textbf{" + s + "}", pos="right")
    for k, row in enumerate(rows):
        y = top - first - step * k
        c.segment((0.2, y + step / 2), (right, y + step / 2), color=PALE, width=0.8)
        for j, (x, cell) in enumerate(zip(xs, row, strict=True)):
            cell = (cell,) if isinstance(cell, str) else cell
            for i, s in enumerate(cell):
                words(c, x, y + gap * (len(cell) - 1) / 2 - gap * i, s, pos="right", color=(colors or {}).get((k, j), INK))


__all__ = [
    "BACK",
    "BAD",
    "BELL",
    "EARTH",
    "FILL",
    "FULL",
    "GREEN",
    "GREY",
    "INK",
    "MARK",
    "PALE",
    "SILENT",
    "WARM",
    "WATER",
    "Plot",
    "atom",
    "card",
    "figure",
    "flag",
    "glass",
    "grid",
    "leaf",
    "lines",
    "marks",
    "math",
    "np",
    "page",
    "pools",
    "ring",
    "tint",
    "wavy",
    "way",
    "words",
]
