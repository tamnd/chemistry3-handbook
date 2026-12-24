"""Shared by the figures of E2, Chapter 1: a plot in centimetres, words, wide arrows for flows, a tub, and small drawings.

A flow is a wide arrow, and its width is the flow. As in _e2.way, a source has a full head and a sink an open one. The curves
of the chapter come from one function, `after`, the formula eq:wdg-approach.
"""

import math

import numpy as np
from _e2 import (
    AIR,
    COMPUTED,
    GREY,
    LIFE,
    SOIL,
    STRUT,
    STUFF,
    WATER,
    page,
    sign,
    store,
    tint,
    way,
)
from chb.figlib import BACK, FILL, FULL, figure

FINE, INK = "footnotesize", "ink"
BLUE = "#7DB3D8"                          # water in a tub or in a lake


def after(t, start, end, tau):
    """The store at the time t, when it was `start` at time zero and goes to `end` with the residence time tau."""
    return end + (start - end) * np.exp(-np.asarray(t, float) / tau)


def follow(source, start, tau, years, step=0.01):
    """The store for a source that changes in time, in small steps: times and stores."""
    t = np.arange(0, years + step / 2, step)
    m = np.empty_like(t)
    m[0] = start
    for k in range(1, len(t)):
        m[k] = m[k - 1] + step * (source(t[k - 1] + step / 2) - m[k - 1] / tau)
    return t, m


# ------------------------------------------------------------------------------------------------ the plot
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
            c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
            c.text((x0 - 0.16, v), number(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.at(x, 0)[0]
            c.segment((u, y0 - 0.09), (u, y0), color=INK, width=0.6)
            c.text((u, y0 - 0.32), STRUT + number(x, fx), size=FINE, tick=True)
        if zero:
            c.segment(self.at(self.xs[0], 0), self.at(self.xs[1], 0), color=GREY, width=0.5, layer=BACK)
        if left:
            c.segment((x0, y0), (x0, y1), color=INK, width=0.8)
        if bottom:
            c.segment((x0, y0), (x1, y0), color=INK, width=0.8)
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

    def upright(self, x, y0=None, y1=None, color=STUFF, width=1.0, dash="dashed"):
        self.c.segment(self.at(x, self.ys[0] if y0 is None else y0), self.at(x, self.ys[1] if y1 is None else y1), color=color, width=width, dash=dash)

    def level(self, y, a=None, b=None, color=STUFF, width=1.0, dash="dashed"):
        self.c.segment(self.at(self.xs[0] if a is None else a, y), self.at(self.xs[1] if b is None else b, y), color=color, width=width, dash=dash)

    def room(self, a, b, color=STUFF, k=0.9):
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


def words(c, x, y, text, color=INK, pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), STRUT + text, color=color, pos=pos, **kw)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the middle of the first one."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


# ------------------------------------------------------------------------------------------------ flows and tubs
def flow(c, p, q, wide, source=True, color=STUFF, text="", side=90, **kw):
    """A wide arrow from p to q. wide is the width of its body in centimetres. Words stand beside its middle."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    head, wing = min(0.5 * d, 0.22 + 0.55 * wide), wide / 2 + 0.13
    at = lambda s, w: (p[0] + s * u[0] - w * u[1], p[1] + s * u[1] + w * u[0])
    h = wide / 2
    c.polygon([at(0, h), at(d - head, h), at(d - head, wing), q, at(d - head, -wing), at(d - head, -h), at(0, -h)],
              color=color, fill=color if source else "white", width=1.1)
    if text:
        words(c, *at(d / 2, 0), text, color, pos=side, **{"gap": 3 + 14.2 * wide, **kw})


def tub(c, x0, y0, x1, y1, level, hole=0.3, water=BLUE, mark=True):
    """A tub, open above, with a hole in the middle of its ground. level is the share of its height that is full."""
    m = (x0 + x1) / 2
    top = y0 + level * (y1 - y0)
    if level > 0:
        c.polygon([(x0, y0), (x1, y0), (x1, top), (x0, top)], fill=tint(water, 0.35), color=None, layer=FILL)
        if mark:
            c.segment((x0, top), (x1, top), color=WATER, width=1.2)
    c.path([(x0, y1), (x0, y0), (m - hole / 2, y0)], color=INK, width=2.0)
    c.path([(m + hole / 2, y0), (x1, y0), (x1, y1)], color=INK, width=2.0)
    return top


def tap(c, x, y, shut=False):
    """A tap whose mouth is at (x, y). The pipe comes from the left."""
    c.path([(x - 1.0, y + 0.5), (x + 0.15, y + 0.5), (x + 0.15, y), (x - 0.15, y), (x - 0.15, y + 0.22), (x - 1.0, y + 0.22)], closed=True,
           color=INK, fill="#D1D5DB", width=0.9)
    c.segment((x - 0.3, y + 0.5), (x - 0.3, y + 0.72), color=INK, width=1.4)
    if shut:
        c.segment((x - 0.3, y + 0.62), (x - 0.3, y + 0.86), color=INK, width=2.4)
    else:
        c.segment((x - 0.52, y + 0.74), (x - 0.08, y + 0.74), color=INK, width=2.4)


def drop(c, x, y, r=0.3, color=WATER, k=0.45):
    """A drop of water with its round part at (x, y)."""
    a = np.linspace(math.radians(145), math.radians(395), 40)
    c.polygon([(x, y + 2.0 * r)] + [(x + r * math.cos(v), y + r * math.sin(v)) for v in a], color=color, fill=tint(color, k), width=1.2)


def ground(c, x0, x1, y, color=SOIL, low=0.22):
    c.polygon([(x0, y - low), (x1, y - low), (x1, y), (x0, y)], fill=tint(color, 0.7), color=None, layer=FILL)
    c.segment((x0, y), (x1, y), color=color, width=1.1)


def house(c, x, y, w=0.8, h=0.6, chimney=True, fill="#E5E7EB"):
    """A house that stands on (x, y). Gives the mouth of its chimney."""
    if chimney:
        c.polygon([(x + 0.2 * w, y + h), (x + 0.38 * w, y + h), (x + 0.38 * w, y + 1.75 * h), (x + 0.2 * w, y + 1.75 * h)], fill="#9CA3AF", color=INK, width=0.7)
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x, y + 1.55 * h), (x - w / 2, y + h)], fill=fill, color=INK, width=0.9)
    c.polygon([(x - 0.12 * w, y), (x + 0.12 * w, y), (x + 0.12 * w, y + 0.5 * h), (x - 0.12 * w, y + 0.5 * h)], fill="white", color=INK, width=0.6)
    return x + 0.29 * w, y + 1.75 * h


def fish(c, x, y, s=0.5, color=LIFE):
    """A fish that swims to the left, 2.6 s long."""
    t = np.linspace(0, 1, 30)
    back = [(x - s + 2 * s * v, y + 0.48 * s * math.sin(math.pi * v) ** 0.8) for v in t]
    belly = [(a, 2 * y - b) for a, b in back]
    c.polygon([(x + 0.85 * s, y), (x + 1.55 * s, y + 0.5 * s), (x + 1.35 * s, y), (x + 1.55 * s, y - 0.5 * s)], fill=tint(color, 0.45), color=color, width=0.9)
    c.polygon(back + belly[::-1], fill=tint(color, 0.6), color=color, width=1.0)
    c.point((x - 0.62 * s, y + 0.1 * s), color=INK, r=1.0)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "FILL", "FINE", "FULL", "GREY", "INK", "LIFE", "SOIL", "STRUT", "STUFF", "WATER", "Plot", "after",
           "card", "drop", "figure", "fish", "flow", "follow", "ground", "house", "lines", "math", "np", "number", "page", "sign", "store", "tap",
           "tint", "tub", "way", "words"]
