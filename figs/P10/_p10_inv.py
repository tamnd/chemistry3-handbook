"""Shared by the figures of Chapter 8 of P10: a page and a plot in centimetres, a bottle, a wall with seats, ions, a leaf, a fish.

An active atom is an orange disc, a plain one is grey. A seat on a wall is a small round hollow. A measured value is a full dot, an invented one an
open ring. A curve from an equation carries the word "model".
"""

import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
HOT, BLUE, GREEN, YELLOW, VIOLET = "#C2410C", "#1D4ED8", "#15803D", "#A16207", "#6D28D9"
WATER = "#E3F0FA"
GLASS = "#C9D3DC"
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


def bold(text):
    return "\\textbf{" + text + "}"


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def power(n):
    return "1" if n == 0 else f"$10^{{{n}}}$"


def sci(v, digits=1):
    """A number as a times a power of ten."""
    n = math.floor(math.log10(v))
    m = f"{v / 10**n:.{digits}f}"
    if float(m) >= 10:
        m, n = f"{1:.{digits}f}", n + 1
    return f"${m} \\times 10^{{{n}}}$"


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


def logs(f, exponents, size=FINE):
    """Marks and powers of ten at the left side of a plot whose vertical numbers are exponents."""
    x0 = f.frame[0]
    for e in exponents:
        y = f.at(0, e)[1]
        f.c.segment((x0 - 0.09, y), (x0, y), color=AXIS, width=0.6)
        words(f.c, x0 - 0.17, y, power(e), pos="left", size=size, tick=True)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def dot(c, x, y, color=INK, r=0.12):
    c.circle((x, y), r, fill=color, color=color, width=0.8)


def ring(c, x, y, color=INK, r=0.12):
    c.circle((x, y), r, fill="white", color=color, width=1.2)


def ion(c, x, y, r=0.17, hot=False):
    """An ion of the metal: orange when its nucleus decays, grey when it does not."""
    c.circle((x, y), r, fill=HOT if hot else tint(GREY, 0.55), color=HOT if hot else GREY, width=0.8)


def bottle(c, x, y, w, h, level=0.7, liquid=WATER, cap=True):
    """A closed bottle with its lower left corner at (x, y). Gives the box of the water: x0, y0, x1, y1."""
    b, s, n = y + 0.7 * h, y + 0.82 * h, y + 0.9 * h
    k = 0.1 * w
    top = y + level * 0.7 * h
    c.polygon([(x, top), (x, y + k), (x + k, y), (x + w - k, y), (x + w, y + k), (x + w, top)], fill=liquid, color=None, layer=FILL)
    c.segment((x, top), (x + w, top), color=BLUE, width=0.7)
    a, d = x + 0.3 * w, x + 0.7 * w
    c.path([(a, n), (a, s), (x, b), (x, y + k), (x + k, y), (x + w - k, y), (x + w, y + k), (x + w, b), (d, s), (d, n)], color=INK, width=1.5)
    if cap:
        c.polygon([(a - 0.05 * w, n), (d + 0.05 * w, n), (d + 0.05 * w, y + h), (a - 0.05 * w, y + h)], fill=tint(GREY, 0.3), color=INK, width=0.8, layer=FILL)
    return x, y, x + w, top


def beaker(c, x, y, w, h, level=0.7, liquid=WATER):
    top = y + level * h
    c.polygon([(x, y), (x + w, y), (x + w, top), (x, top)], fill=liquid, color=None, layer=FILL)
    c.segment((x, top), (x + w, top), color=BLUE, width=0.7)
    c.path([(x - 0.1, y + h), (x, y + h - 0.1), (x, y), (x + w, y), (x + w, y + h - 0.1), (x + w + 0.1, y + h)], color=INK, width=1.5)


def wall(c, x0, x1, y, n, r=0.18, depth=0.55, water=WATER):
    """A piece of a wall with n seats in its upper side at the height y. Gives the places of the seats."""
    step = (x1 - x0) / n
    seats = [(x0 + step * (k + 0.5), y) for k in range(n)]
    c.polygon([(x0, y - depth), (x1, y - depth), (x1, y), (x0, y)], fill=GLASS, color=None, layer=FILL)
    line = [(x0, y)]
    for u, v in seats:
        bow = [(u - r * math.cos(t), v - r * math.sin(t)) for t in np.linspace(0, math.pi, 15)]
        c.polygon(bow, fill=water, color=None, layer=FILL)
        line += bow
    c.path([*line, (x1, y)], color=INK, width=1.0)
    return seats


def spread(rng, box, n, gap, taken=(), tries=20000):
    """n places in a box, each at least `gap` from the others and from the taken ones."""
    x0, y0, x1, y1 = box
    out = []
    for _ in range(tries):
        if len(out) == n:
            break
        p = (x0 + (x1 - x0) * rng.random(), y0 + (y1 - y0) * rng.random())
        if all(math.hypot(p[0] - a, p[1] - b) > gap for a, b in [*out, *taken]):
            out.append(p)
    assert len(out) == n, (len(out), n)
    return out


def fish(c, x, y, size=0.3, marked=False, left=False):
    """A small fish: black when it carries a mark, white when not."""
    s = -1 if left else 1
    body = [(x + s * size * (0.5 * math.cos(t) + 0.08), y + 0.2 * size * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 17)[:-1]]
    tail = [(x - s * 0.36 * size, y), (x - s * 0.62 * size, y + 0.2 * size), (x - s * 0.62 * size, y - 0.2 * size)]
    for p in (tail, body):
        c.polygon(p, fill=INK if marked else "white", color=INK, width=0.6)


def leaf(c, x, y, long, turn=90.0, fill="#7BB661", vein="#2F6B2A", edge=INK, wide=0.42, width=1.2):
    """A leaf with its foot at (x, y) and its tip in the direction `turn`, in degrees."""
    a = math.radians(turn)

    def at(u, v):
        return (x + long * (u * math.cos(a) - v * math.sin(a)), y + long * (u * math.sin(a) + v * math.cos(a)))

    side = [(u, wide * math.sin(math.pi * u**0.8) * (1 - 0.25 * u)) for u in np.linspace(0, 1, 30)]
    c.polygon([at(u, v) for u, v in side] + [at(u, -v) for u, v in reversed(side)], fill=fill, color=edge, width=0.8, layer=FILL)
    c.segment(at(-0.12, 0), at(0.95, 0), color=vein, width=width * 1.5)
    for u in (0.18, 0.34, 0.5, 0.66, 0.8):
        v = 0.62 * wide * math.sin(math.pi * u**0.8) * (1 - 0.25 * u)
        for s in (1, -1):
            c.segment(at(u, 0), at(u + 0.1, s * v), color=vein, width=width)


__all__ = [
    "BACK", "BLUE", "FILL", "FINE", "FULL", "GLASS", "GREEN", "GREY", "HOT", "INK", "PALE", "VIOLET", "WATER", "YELLOW", "Plot", "beaker", "bold", "bottle", "card", "dot", "figure",
    "fish", "ion", "leaf", "logs", "math", "np", "page", "power", "ring", "sci", "spread", "tint", "wall", "words",
]
