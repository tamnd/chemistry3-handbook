"""Shared by the figures of Chapter 1 of P9: a page and a plot in centimetres, cards and lines of words, the colour of a wavelength, a sheet of
newspaper, a molecule and its star, a photon.

A straight arrow is light and a wavy arrow is no light. A molecule is grey, and a star beside it says that it is excited. Heat is grey, a glow is
blue, a reaction is green, with a word beside each colour. The colour of a wavelength is a sketch for the eye and no measurement.
"""

import itertools
import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
GLOW, DONE, HEAT, STAR, BAD = "#1D4ED8", "#15803D", "#6B7280", "#B45309", "#B91C1C"
K = 119626.565638697                     # kJ nm/mol, N_A h c
RT = 2.47895702960239                    # kJ/mol at 298.15 K
STRUT = r"\strut "                       # keeps the words of a row on one line
FINE = "footnotesize"
AXIS = "ink"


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


def hue(nm):
    """A colour for a wavelength in nm, dark enough for a line on white. Ultraviolet is a grey violet."""
    marks = ((250, (0x5B, 0x4B, 0x6E)), (385, (0x5B, 0x3A, 0x86)), (420, (0x5B, 0x2B, 0xB8)), (450, (0x1D, 0x4E, 0xD8)), (490, (0x0E, 0x74, 0x90)), (530, (0x15, 0x80, 0x3D)),
             (575, (0x8A, 0x7A, 0x00)), (600, (0xC2, 0x5A, 0x0C)), (650, (0xC0, 0x22, 0x22)), (750, (0x8B, 0x1A, 0x1A)))
    nm = min(max(nm, marks[0][0]), marks[-1][0])
    for (a, p), (b, q) in itertools.pairwise(marks):
        if nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q, strict=True))
    return "#000000"


def photon(c, p, q, nm=450, width=1.9):
    """A photon on its way: a straight arrow in its colour."""
    c.arrow(p, q, color=hue(nm), width=width)


def wavy(c, p, q, color=HEAT, width=1.3, amp=0.09, turns=4):
    """A wavy arrow: a step without light."""
    (x0, y0), (x1, y1) = p, q
    long = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    end = max(0.0, long - 0.28)
    pts = [(x0 + ux * s - uy * amp * math.sin(2 * math.pi * turns * s / end), y0 + uy * s + ux * amp * math.sin(2 * math.pi * turns * s / end)) for s in np.linspace(0, end, 90)]
    c.path(pts, color=color, width=width)
    c.arrow((x0 + ux * end, y0 + uy * end), q, color=color, width=width)


def star(c, x, y, r=0.16, color=STAR):
    """The star of an excited molecule."""
    pts = [((r if k % 2 == 0 else 0.42 * r) * math.cos(math.pi / 2 + k * math.pi / 5) + x, (r if k % 2 == 0 else 0.42 * r) * math.sin(math.pi / 2 + k * math.pi / 5) + y) for k in range(10)]
    c.polygon(pts, fill=color, color=None, layer=MARK)


def ball(c, x, y, r=0.2, excited=False, color=GREY):
    """A molecule. An excited one is orange with a star in it."""
    c.circle((x, y), r, color=INK if excited else color, fill=tint(STAR, 0.7) if excited else tint(color, 0.6), width=1.1 if excited else 0.8)
    if excited:
        star(c, x, y, 0.75 * r)


def sheet(c, x0, y0, x1, y1, paper="#FAFAF7", edge=INK, rows=5, title=True):
    """A page of newspaper: a head line and two columns of lines."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=paper, color=edge, width=1.0, layer=FILL)
    w, h = x1 - x0, y1 - y0
    if title:
        c.segment((x0 + 0.12 * w, y1 - 0.14 * h), (x1 - 0.12 * w, y1 - 0.14 * h), color=INK, width=2.4)
    for k in range(rows):
        y = y1 - (0.3 + 0.6 * k / max(1, rows - 1)) * h
        for a, b in ((0.12, 0.46), (0.54, 0.88)):
            c.segment((x0 + a * w, y), (x0 + b * w, y), color=GREY, width=0.8)


def sun(c, x, y, r=0.4):
    """The Sun as a sign: a small disc with rays."""
    c.circle((x, y), r, color=STAR, fill=tint("#F2B705", 0.35), width=1.0)
    for k in range(10):
        t = 2 * math.pi * k / 10
        c.segment((x + 1.25 * r * math.cos(t), y + 1.25 * r * math.sin(t)), (x + 1.65 * r * math.cos(t), y + 1.65 * r * math.sin(t)), color=STAR, width=1.1)


def grid(c, xs, top, heads, rows, step, first=0.95, colors=None, gap=0.5):
    """A table. xs are the left ends of the columns, rows are tuples of cells, and a cell is a string or a tuple of lines."""
    for x, s in zip(xs, heads, strict=True):
        words(c, x, top, "\\textbf{" + s + "}", pos="right")
    for k, row in enumerate(rows):
        y = top - first - step * k
        c.segment((0.2, y + step / 2), (13.4, y + step / 2), color=PALE, width=0.8)
        for j, (x, cell) in enumerate(zip(xs, row, strict=True)):
            cell = (cell,) if isinstance(cell, str) else cell
            for i, s in enumerate(cell):
                words(c, x, y + gap * (len(cell) - 1) / 2 - gap * i, s, pos="right", color=(colors or {}).get((k, j), INK))


__all__ = [
    "BACK",
    "BAD",
    "DONE",
    "FILL",
    "FULL",
    "GLOW",
    "GREY",
    "HEAT",
    "INK",
    "PALE",
    "RT",
    "STAR",
    "K",
    "Plot",
    "ball",
    "card",
    "figure",
    "grid",
    "hue",
    "lines",
    "math",
    "np",
    "page",
    "photon",
    "sheet",
    "star",
    "sun",
    "tint",
    "wavy",
    "way",
    "words",
]
