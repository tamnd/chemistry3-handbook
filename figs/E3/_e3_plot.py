"""Shared by the chapters of E3: a plot in centimetres, lines of words, cards, jars and dishes."""

import math

import numpy as np
from _e3 import (
    COMPUTED,
    FAT_LIGHT,
    GREY,
    INK,
    INVENTED,
    MEASURED,
    PROTEIN,
    STRUT,
    SUGAR,
    WATER,
    page,
    tint,
    words,
)
from chb.figlib import BACK, FILL, FULL, figure

FINE = "footnotesize"
AXIS = "ink"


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


def jar(c, x, y, w=1.5, h=1.8, level=0.8, fill="#E5E7EB", lid=True):
    """A jar of glass that stands with its middle on (x, y); level is the full share of its height."""
    a, b, s = x - w / 2, x + w / 2, 0.14 * w
    body = [(a + s, y), (b - s, y), (b, y + s), (b, y + h - s), (b - s, y + h), (a + s, y + h), (a, y + h - s), (a, y + s)]
    top = y + level * (h - s)
    if level > 0:
        c.polygon([(a + s, y), (b - s, y), (b, y + s), (b, top), (a, top), (a, y + s)], fill=fill, color=None, layer=FILL)
        c.segment((a, top), (b, top), color=INK, width=0.7)
    c.polygon(body, color=INK, width=1.3)
    if lid:
        c.polygon([(a + s, y + h), (b - s, y + h), (b - s, y + h + 0.22), (a + s, y + h + 0.22)], color=INK, fill="#9CA3AF", width=1.0)
    return top


def bowl(c, x, y, w=2.0, h=0.8, level=0.0, fill="white", water=None):
    """A bowl that stands with its middle on (x, y). level: the share of its height with water."""
    def at(t):
        return w * (0.28 + 0.22 * math.sqrt(t))
    side = np.linspace(0, 1, 20)
    if level > 0:
        part = side * level
        c.polygon([(x - at(t), y + h * t) for t in part][::-1] + [(x + at(t), y + h * t) for t in part], fill=water or tint(WATER, 0.55), color=None, layer=FILL)
    c.path([(x - at(t), y + h * t) for t in side][::-1] + [(x + at(t), y + h * t) for t in side], color=INK, width=1.4)


__all__ = [
    "AXIS",
    "BACK",
    "COMPUTED",
    "FAT_LIGHT",
    "FILL",
    "FINE",
    "FULL",
    "GREY",
    "INK",
    "INVENTED",
    "MEASURED",
    "PROTEIN",
    "STRUT",
    "SUGAR",
    "WATER",
    "Plot",
    "bowl",
    "card",
    "figure",
    "jar",
    "lines",
    "math",
    "np",
    "number",
    "page",
    "tint",
    "way",
    "words",
]
