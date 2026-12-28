"""Shared by the figures of Chapter 3 of E4: a page and a plot in centimetres, ions as circles with the scale of their radii, seats,
minerals in the colours of the volume, the model of the misfit, and the tables of data/E4.

Olivine is green, pyroxene brown, plagioclase pale blue, garnet red, quartz clear with a grey line, melt orange and water blue, always with a
word or with the letters ol, px, pl, gt and qz. A measured point is a full dot and an invented one an open ring. A curve from an equation
has the word "model" beside it. No picture shows a real stone.
"""

import csv
import math
import os

import numpy as np
from chb.figlib import BACK, FILL, FULL, LABEL, MARK, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
OLIVINE, PYROXENE, PLAGIOCLASE, GARNET, MELT, WATER = "#4D7C0F", "#8B4513", "#5B8DB8", "#B91C1C", "#EA580C", "#2B6CB0"
KFELDSPAR, MICA, QUARTZ = "#D9A08B", "#4B5563", "#F3F4F6"
BAD = "#BE123C"
ION = {"Mg": OLIVINE, "Fe": "#B45309", "Ni": "#0F766E", "Ba": "#7C3AED", "Ca": "#1D4ED8", "Na": "#A16207", "Al": "#BE185D", "Si": "#374151", "O": "#9CA3AF"}
W = 13.46                                # the width of a full figure in centimetres
STRUT = r"\strut "                       # keeps the words of a row on one line
FINE = "footnotesize"
AXIS = "ink"
HERE = os.path.dirname(os.path.abspath(__file__))
RGAS, AVOGADRO = 8.314462618, 6.02214076e23
MOLAR = {"SiO2": (60.08, 1, 2), "Al2O3": (101.96, 2, 3), "FeO": (71.84, 1, 1), "MgO": (40.30, 1, 1), "CaO": (56.08, 1, 1), "Na2O": (61.98, 2, 1), "K2O": (94.20, 2, 1)}


def table(folder, name):
    """The rows of data/E4/FOLDER/extract/NAME as dictionaries. Lines that begin with # are notes."""
    with open(os.path.join(HERE, "..", "..", "data", "E4", folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def radii(neighbours):
    """The radii of data/E4/ion-radii/extract/radii.csv with this number of neighbours, as {(ion, charge): pm}."""
    return {(r["ion"], int(r["charge"])): float(r["radius_pm"]) for r in table("ion-radii", "radii.csv") if int(r["neighbours"]) == neighbours}


def share(r, r0=72.0, gpa=150.0, celsius=1300.0):
    """The share of a guest of the radius r (pm) that enters the seat r0, from the model of the chapter (eq:gst-fit)."""
    r = np.asarray(r, float)
    bracket = 1e-36 * (r0 / 2 * (r - r0) ** 2 + (r - r0) ** 3 / 3)
    return np.exp(-4 * math.pi * gpa * 1e9 * AVOGADRO / (RGAS * (celsius + 273.15)) * bracket)


def seats(percent, oxygens):
    """The metal ions for so many oxygens from an analysis {oxide: percent by mass}."""
    f = oxygens / sum(p / MOLAR[o][0] * MOLAR[o][2] for o, p in percent.items())
    return {o: p / MOLAR[o][0] * MOLAR[o][1] * f for o, p in percent.items()}


def ten(k):
    """A tick 10^k."""
    return f"10$^{{{k:g}}}$"


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    more.setdefault("gap", 0)
    c.text((x, y), STRUT + text, pos=pos, color=color, **more)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other. (x, y) is the first one, by default its left end."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def comma(v):
    return f"{v:,.0f}"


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

    def rings(self, xs, ys, color=INK, r=2.0):
        """Invented points: open rings."""
        for u, v in zip(xs, ys, strict=True):
            self.c.circle(self.at(u, v), 0.035 * r, color=color, fill="white", width=1.2, layer=MARK)

    def squares(self, xs, ys, color=INK, s=0.07):
        """Computed points: small squares."""
        for u, v in zip(xs, ys, strict=True):
            x, y = self.at(u, v)
            self.c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="white", color=color, width=1.2, layer=MARK)


def rect(c, x0, y0, x1, y1, color=INK, fill=None, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, layer=layer)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def way(c, p, q, color=INK, width=1.4, **kw):
    """An arrow from p to q."""
    c.arrow(p, q, color=color, width=width, **kw)


def cross(c, x, y, s=0.45, color=BAD, width=3.0):
    """The red cross of a wrong picture."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width, layer=LABEL)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width, layer=LABEL)


def ball(c, x, y, r, color, text="", k=0.72, size="", width=1.2, layer=FILL):
    """An ion as a circle of the radius r in centimetres, with a word in it."""
    c.circle((x, y), r, color=color, fill=tint(color, k), width=width, layer=layer)
    if text:
        words(c, x, y, text, size=size)


def sign(ion, charge):
    """An ion with its charge, as Mg with 2+ above."""
    z = "" if abs(charge) == 1 else str(abs(charge))
    return rf"{ion}$^{{{z}{'+' if charge > 0 else '-'}}}$"


def around(c, x, y, seat, oxygen, n=6, turn=0.0, shift=0.0, color="#9CA3AF"):
    """n oxygens around a seat, on a circle: each one touches a guest of the radius seat, plus shift."""
    for k in range(n):
        a = math.radians(turn + 360 * k / n)
        d = seat + oxygen + shift
        c.circle((x + d * math.cos(a), y + d * math.sin(a)), oxygen, color=color, fill=tint(color, 0.8), width=0.9, layer=BACK)


def grains(x0, y0, x1, y1, n, seed, rounds=12, clear=()):
    """n grains that fill the box: each is the part of the box that is nearest to its point. The points are spread by moving
    them to the middle of their part again and again. clear are places (x, y, r) that hold no point."""
    rng = np.random.default_rng(seed)
    p = np.column_stack([rng.uniform(x0, x1, n), rng.uniform(y0, y1, n)])
    for k in range(rounds + 1):
        cells = [cell(p, i, x0, y0, x1, y1) for i in range(n)]
        if k < rounds:
            p = np.array([np.mean(q, axis=0) if len(q) else p[i] for i, q in enumerate(cells)])
    return [q for q, m in zip(cells, p, strict=True) if len(q) > 2 and not any(math.hypot(m[0] - u, m[1] - v) < r for u, v, r in clear)]


def cell(p, i, x0, y0, x1, y1):
    """The part of the box that is nearer to the point i than to all others, as a polygon."""
    q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    order = np.argsort(np.hypot(*(p - p[i]).T))[1:40]
    for j in order:
        n = p[j] - p[i]
        m = (p[j] + p[i]) / 2
        out = []
        for a, b in zip(q, q[1:] + q[:1], strict=True):
            da, db = np.dot(np.subtract(a, m), n), np.dot(np.subtract(b, m), n)
            if da <= 0:
                out.append(a)
            if da * db < 0:
                t = da / (da - db)
                out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        q = out
        if not q:
            return []
    return q


def bold(c, x, y, text, **kw):
    words(c, x, y, rf"\textbf{{{text}}}", **kw)


__all__ = ["AVOGADRO", "BACK", "BAD", "FILL", "FINE", "FULL", "GARNET", "GREY", "INK", "ION", "KFELDSPAR", "LABEL", "MARK", "MELT", "MICA", "MOLAR", "OLIVINE", "PALE", "PLAGIOCLASE", "PYROXENE", "QUARTZ", "RGAS", "STRUT", "WATER", "Plot", "W", "around", "ball", "bold", "card", "comma", "cross", "figure", "grains", "lines", "math", "np", "number", "page", "radii", "rect", "seats", "share", "sign", "table", "ten", "tint", "way", "words"]
