"""Shared by the figures of F5, Chapter 7: the record of the lab, the transform, the windows and the smoothing.

Nothing here comes from the Go program. The transform is numpy.fft, and the weights of the parabola come from a fit, so
that a picture and a listing are two ways to the same answer. Run as a program, this file writes the record of the lab.
"""

import os

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

from chb.figlib import BACK, FILL, FULL, figure

FINE, INK, PAPER = "footnotesize", "ink", "#F6F4EE"
ONE, TWO = "#6D28D9", "#0E7490"                            # two colours of infrared light; nobody can see them, so these are only names
CM = r"cm$^{-1}$"
HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = os.path.join(HERE, "..", "..", "examples", "F5", "data", "07-three-lines.csv")
LASER = 632.8e-7                                           # cm, the red light of helium and neon
LINES = ((1001, 1.0), (1013, 0.9), (1041, 0.02))           # invented: wavenumber in 1/cm, height
READINGS, STEP, SEED, NOISE = 1024, 4 * LASER, 7, 0.02


def make_record():
    """Path differences in cm and readings of the lab record, rounded as in the file."""
    k = np.arange(READINGS) - READINGS // 2
    y = sum(h * np.cos(2 * np.pi * v * k * STEP) for v, h in LINES)
    return k * STEP, np.round(y + NOISE * np.random.default_rng(SEED).normal(size=READINGS), 4)


def record():
    """The same, read from the file."""
    x, y = np.loadtxt(RECORD, delimiter=",", skiprows=2, unpack=True)
    return x * 1e-4, y


# ------------------------------------------------------------------------------------------------ what a window does to a line
def box(d, length):
    """The line of one colour, d away from its place, for a record from -length to length with a hard end. The top is 1."""
    return np.sinc(2 * np.asarray(d, float) * length)


def triangle(d, length):
    return np.sinc(np.asarray(d, float) * length) ** 2


def hann(d, length):
    z = 2 * np.asarray(d, float) * length
    return np.sinc(z) + 0.5 * np.sinc(z - 1) + 0.5 * np.sinc(z + 1)


def many(shape, colours, length):
    """The spectrum of some colours (place, height), as a function of the wavenumber."""
    return lambda v: sum(h * shape(np.asarray(v, float) - place, length) for place, h in colours)


def wave(colours):
    """The record of some colours (place, height), as a function of the path difference in cm."""
    return lambda x: sum(h * np.cos(2 * np.pi * place * np.asarray(x, float)) for place, h in colours)


def mean_of(y, m):
    """The mean of 2m + 1 neighbours. The first m and the last m values fall away."""
    return np.convolve(y, np.ones(2 * m + 1) / (2 * m + 1), "valid")


def parabola_of(y, m):
    """The middle of the best parabola through 2m + 1 neighbours, by least squares."""
    k = np.arange(-m, m + 1.0)
    weights = np.linalg.pinv(np.stack([k ** 0, k, k * k], 1))[0]
    return np.convolve(y, weights[::-1], "valid")


assert abs(hann(0.5, 1) - 0.5) < 1e-12 and abs(box(0.3017, 1) - 0.5) < 1e-3 and abs(triangle(0.443, 1) - 0.5) < 1e-3
assert abs(35 * parabola_of([0, 0, 1, 0, 0], 2)[0] - 17) < 1e-9 and abs(parabola_of([6, 9, 10, 9, 6], 2)[0] - 10) < 1e-9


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
            c.segment(self.at(self.xs[0], 0), self.at(self.xs[1], 0), color=RAW, width=0.5, layer=BACK)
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

    def stems(self, xs, ys, color=INK, width=2.2, r=0, hollow=False):
        for u, v in zip(xs, ys, strict=True):
            if abs(v) > 1e-9:
                self.c.segment(self.at(u, 0), self.at(u, v), color=color, width=width)
        if r:
            self.dots(xs, ys, r, color, hollow)

    def upright(self, x, y0=None, y1=None, color=CHOSEN, width=1.0, dash="dashed"):
        self.c.segment(self.at(x, self.ys[0] if y0 is None else y0), self.at(x, self.ys[1] if y1 is None else y1), color=color, width=width, dash=dash)

    def level(self, y, a=None, b=None, color=CHOSEN, width=1.0, dash="dashed"):
        self.c.segment(self.at(self.xs[0] if a is None else a, y), self.at(self.xs[1] if b is None else b, y), color=color, width=width, dash=dash)

    def room(self, a, b, color=CHOSEN, k=0.9):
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


def letter(c, x, y, text, color=INK):
    words(c, x, y, r"\textbf{" + text + "}", color)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


# ------------------------------------------------------------------------------------------------ the record of the lab
def write():
    with open(RECORD, "w", encoding="utf-8") as f:
        f.write("# computed for the lab of F5, Chapter 7: an interferometer that never existed, three lines and noise\npath_um,reading\n")
        for x, y in zip(*make_record(), strict=True):
            f.write(f"{x * 1e4:.4f},{y:.4f}\n")


__all__ = ["BACK", "BAD", "CHOSEN", "CM", "FILL", "FINE", "FULL", "GOOD", "INK", "LASER", "LOST", "ONE", "PAPER", "RAW", "STRUT", "TWO", "Plot",
           "box", "card", "figure", "hann", "letter", "lines", "many", "mean_of", "np", "number", "page", "parabola_of", "record", "tint", "triangle",
           "wave", "words"]

if __name__ == "__main__":
    write()
