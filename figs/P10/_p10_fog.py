"""Shared by the figures of Chapter 1 of P10: a page and a plot in centimetres, plates, crusts, nuclei and rays.

The rays have the colours of the volume, always with their letter or name: alpha yellow, beta blue, gamma green. A mother is a full disc in teal, a
daughter an open ring in orange. A measured value is a filled mark, an invented one an open ring, and a curve from an equation carries the word "model".
"""

import math
import random

import numpy as np
from chb.figlib import BACK, FILL, MARK, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
MOTHER, DAUGHTER = "#0F6868", "#C2410C"
ALPHA, BETA, GAMMA = "#A16207", "#1D4ED8", "#15803D"
RIGHT, WRONG = "#0F6868", "#BE123C"
SALT, COPPER, WOOD, GLASS, METAL = "#C9B22B", "#B86A3A", "#A98256", "#5B8DB8", "#6B7280"
LAMP = "#B45309"
W = 13.46                                # the width of a full figure in centimetres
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


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other. (x, y) is the first one, by default its left end."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def bold(s):
    return "\\textbf{" + s + "}"


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def comma(v):
    return f"{v:,.0f}"


def box(c, x0, y0, x1, y1, fill=None, color=None, layer=FILL, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, layer=layer, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=BACK)


def way(c, p, q, color=INK, width=1.4, **kw):
    """An arrow from p to q."""
    c.arrow(p, q, color=color, width=width, **kw)


def lead(c, p, q):
    """A thin line from words to the thing that they name."""
    c.segment(p, q, color=GREY, width=0.7, layer=MARK)


def cross(c, x, y, r=0.2, color=WRONG, width=2.2):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width, layer=MARK)


def hook(c, x, y, r=0.17, color=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=color, width=width, layer=MARK)


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, frame, xs, ys):
        self.c, self.frame, self.xs, self.ys = c, frame, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx="{:g}", fy="{:g}"):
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
        c.segment((x0, y0), (x0, y1), color=AXIS, width=0.8)
        c.segment((x0, y0), (x1, y0), color=AXIS, width=0.8)
        if xlabel:
            words(c, (x0 + x1) / 2, y0 - (0.78 if xticks else 0.3), xlabel)
        if ylabel:
            words(c, x0 - 0.1, y1 + 0.3, ylabel, pos="right")

    def curve(self, f, a=None, b=None, color=INK, width=2.0, dash="solid", n=300):
        x = np.linspace(self.xs[0] if a is None else a, self.xs[1] if b is None else b, n + 1)
        self.c.path([self.at(u, v) for u, v in zip(x, f(x), strict=True)], color=color, width=width, dash=dash)

    def mark(self, x, y, r=2.6, color=INK, hollow=False):
        self.c.point(self.at(x, y), color=color, r=r, hollow=hollow)

    def level(self, y, a=None, b=None, color=GREY, width=0.9, dash="dashed"):
        self.c.segment(self.at(self.xs[0] if a is None else a, y), self.at(self.xs[1] if b is None else b, y), color=color, width=width, dash=dash)

    def upright(self, x, y0=None, y1=None, color=GREY, width=0.9, dash="dashed"):
        self.c.segment(self.at(x, self.ys[0] if y0 is None else y0), self.at(x, self.ys[1] if y1 is None else y1), color=color, width=width, dash=dash)

    def text(self, x, y, text, color=INK, pos="center", **kw):
        kw.setdefault("gap", 0)
        self.c.text(self.at(x, y), STRUT + text, color=color, pos=pos, **kw)


# ------------------------------------------------------------------------------------------ things

def blob(x, y, rx, ry, seed=3, rough=0.07, n=40):
    """The points of an uneven round outline: a crust of salt."""
    rng = random.Random(seed)
    a = [rng.uniform(-1, 1) for _ in range(5)]
    b = [rng.uniform(0, 2 * math.pi) for _ in range(5)]
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        s = 1 + rough * sum(a[j] * math.sin((j + 2) * t + b[j]) for j in range(5))
        out.append((x + rx * s * math.cos(t), y + ry * s * math.sin(t)))
    return out


def crust(c, x, y, rx, ry, seed=3, fill=None, color=SALT, layer=FILL, grains=0):
    c.polygon(blob(x, y, rx, ry, seed), fill=fill or tint(SALT, 0.35), color=color, width=0.8, layer=layer)
    rng = random.Random(seed + 9)
    for _ in range(grains):
        t, s = rng.uniform(0, 2 * math.pi), 0.85 * math.sqrt(rng.random())
        c.circle((x + rx * s * math.cos(t), y + ry * s * math.sin(t)), 0.035, color=None, fill="#7A6A12", layer=layer)


def plus(x, y, long, wide):
    """The corners of an upright cross."""
    a, b = wide / 2, long / 2
    return [(x - a, y - b), (x + a, y - b), (x + a, y - a), (x + b, y - a), (x + b, y + a), (x + a, y + a), (x + a, y + b), (x - a, y + b), (x - a, y + a), (x - b, y + a),
            (x - b, y - a), (x - a, y - a)]


def lamp(c, x, y, r=0.3, color=LAMP):
    """The Sun as a sign: a small disc with rays."""
    c.circle((x, y), r, color=color, fill=tint("#F2B705", 0.35), width=1.0, layer=FILL)
    for k in range(10):
        t = 2 * math.pi * k / 10
        c.segment((x + 1.3 * r * math.cos(t), y + 1.3 * r * math.sin(t)), (x + 1.75 * r * math.cos(t), y + 1.75 * r * math.sin(t)), color=color, width=1.1)


def nucleus(c, x, y, r, text, new=False, color=None, **kw):
    """A nucleus: a full disc for a mother, an open ring for a daughter."""
    hue = color or (DAUGHTER if new else MOTHER)
    c.circle((x, y), r, color=hue, fill="white" if new else hue, width=1.8, layer=FILL)
    if text:
        words(c, x, y, text, color=hue if new else "white", **kw)


def alpha_ball(c, x, y, r=0.12):
    """An alpha particle: two protons and two neutrons."""
    for dx, dy, full in ((-1, 1, True), (1, 1, False), (-1, -1, False), (1, -1, True)):
        c.circle((x + 0.8 * r * dx, y + 0.8 * r * dy), r, color=ALPHA, fill=ALPHA if full else tint(ALPHA, 0.75), width=0.8, layer=MARK)


def beta_ball(c, x, y, r=0.08):
    c.circle((x, y), r, color=BETA, fill=BETA, width=0.6, layer=MARK)


def wavy(c, p, q, color=GAMMA, width=1.5, amp=0.08, step=0.32, tip=True):
    """A gamma ray: a wave with a tip."""
    (x0, y0), (x1, y1) = p, q
    long = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    end = max(0.0, long - (0.26 if tip else 0))
    n = max(1, round(end / step))
    pts = [(x0 + ux * s - uy * amp * math.sin(2 * math.pi * n * s / end), y0 + uy * s + ux * amp * math.sin(2 * math.pi * n * s / end)) for s in np.linspace(0, end, 24 * n + 1)]
    c.path(pts, color=color, width=width)
    if tip:
        c.arrow((x0 + ux * end, y0 + uy * end), q, color=color, width=width)


def meter(c, x, y, share, r=0.62, color=INK):
    """A round instrument with a needle. share = 1 is the full deflection."""
    c.circle((x, y), r, color=color, fill="white", width=1.2, layer=FILL)
    for k in range(5):
        t = math.radians(150 - 30 * k)
        c.segment((x + 0.74 * r * math.cos(t), y - 0.25 * r + 0.95 * r * math.sin(t)), (x + 0.64 * r * math.cos(t), y - 0.25 * r + 0.82 * r * math.sin(t)), color=GREY, width=0.8, layer=MARK)
    t = math.radians(150 - 120 * share)
    c.segment((x, y - 0.35 * r), (x + 0.72 * r * math.cos(t), y - 0.35 * r + 0.92 * r * math.sin(t)), color=WRONG, width=1.6, layer=MARK)


def table(c, xs, top, heads, rows, step, first=0.95, gap=0.46, end=13.3):
    """A table. xs are the left ends of the columns, rows are tuples of cells, and a cell is a string or a tuple of lines. Gives the heights of the rows."""
    for x, s in zip(xs, heads, strict=True):
        words(c, x, top, bold(s) if s else "", pos="right")
    out = []
    for k, row in enumerate(rows):
        y = top - first - step * k
        out.append(y)
        c.segment((0.15, y + step / 2), (end, y + step / 2), color=PALE, width=0.8)
        for x, cell in zip(xs, row, strict=True):
            cell = (cell,) if isinstance(cell, str) else cell
            for i, s in enumerate(cell):
                if s:
                    words(c, x, y + gap * (len(cell) - 1) / 2 - gap * i, s, pos="right")
    return out


__all__ = [name for name in dir() if not name.startswith("_") and name not in ("random",)]
