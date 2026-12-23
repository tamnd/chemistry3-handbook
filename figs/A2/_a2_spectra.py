"""Sheets of spectra for A2, one for each witness, in the colour of the witness: mass, infrared, carbon and proton, and a map
of two dimensions. The larger shift and the larger wavenumber stand on the left, and the axis names its unit.

    s = carbon(c, (1, 12.8, 1, 4), [(206.5, 0.3), (30.8, 1.0)], left=220, right=0, ticks=range(0, 201, 50))
    s.name(206.5, 0.3, "A")

box is (x0, x1, y0, y1) in centimetres (_a2.page): the axis lies at y0, its numbers and its name need 1 cm below it. A sheet
gives x(value) and y(height) back as centimetres, with heights from 0 to 1. The caption says whether the numbers are measured,
computed or invented, and it names the record.
"""

import numpy as np
from _a2 import CARBON, GREY, INFRARED, MAPS, MASS, PROTON, STRUT, sign

from chb.figlib import spectra
from chb.figlib.geom import fmt


class Sheet:
    """The box of a spectrum with its axis. left is the value at the left edge and right the value at the right edge."""

    def __init__(self, c, box, left, right, who, ticks=(), axis="", colour=GREY, gap=0.95, mark=True):
        self.c, self.box, self.left, self.right, self.who, self.colour = c, box, left, right, who, colour
        x0, x1, y0, y1 = box
        c.segment((x0, y0), (x1, y0), color="ink", width=0.6)
        for t in ticks:
            c.tick((self.x(t), y0), (0, 1), length=5)
            c.label((self.x(t), y0), fmt(t), pos="below", size="footnotesize", gap=3.4, tick=True)
        if axis:
            c.text(((x0 + x1) / 2, y0 - gap), STRUT + axis)
        if who and mark:
            sign(c, who, x0 + 0.2, y1 - 0.2, 0.18)

    def x(self, value):
        x0, x1, _, _ = self.box
        return x0 + (value - self.left) / (self.right - self.left) * (x1 - x0)

    def y(self, height):
        _, _, y0, y1 = self.box
        return y0 + height * (y1 - y0)

    def bar(self, value, height, colour=None, width=1.3, dash="solid"):
        """One line that stands on the axis."""
        self.c.segment((self.x(value), self.y(0)), (self.x(value), self.y(height)), color=colour or self.colour, width=width, dash=dash)

    def name(self, value, height, words, colour="ink", dx=0.0, dy=0.22):
        """Words or a letter above a line."""
        self.c.text((self.x(value) + dx, self.y(height) + dy), STRUT + words, color=colour)


def mass(c, box, peaks, left, right, ticks=(), names=None, width=2.4, axis="$m/z$", **kw):
    """A mass spectrum: peaks are pairs (m/z, height), with 100 for the tallest. The small mass stands on the left. names gives
    words for single peaks, as {43: "43"}."""
    s = Sheet(c, box, left, right, "mass", ticks, axis, MASS, **kw)
    for at, h in peaks:
        s.bar(at, h / 100, width=width)
    for at, words in (names or {}).items():
        s.name(at, max(h for p, h in peaks if p == at) / 100, words)
    return s


def infrared(c, box, bands, left=4000, right=600, ticks=(4000, 3000, 2000, 1000), names=None, axis="wavenumber in cm$^{-1}$", **kw):
    """An infrared spectrum as the light that goes through: bands are (wavenumber, depth from 0 to 1, width in 1/cm), and the
    curve hangs from the top. names gives words under single bands. It is a drawing from a list of bands, so the caption says so."""
    s = Sheet(c, box, left, right, "infrared", ticks, axis, INFRARED, **{"mark": False, **kw})
    v = np.unique(np.concatenate([np.linspace(right, left, 700), *(np.linspace(a - 4 * w, a + 4 * w, 60) for a, _, w in bands)]))
    v = v[(v >= right) & (v <= left)][::-1]
    light = np.ones_like(v)
    for a, depth, w in bands:
        light *= 1 - depth * (w / 2) ** 2 / ((v - a) ** 2 + (w / 2) ** 2)
    low = 0.2 if names else 0.04
    c.path([(s.x(a), s.y(low + (0.96 - low) * t)) for a, t in zip(v, light, strict=True)], color=INFRARED, width=1.2)
    for at, words in (names or {}).items():
        depth = max(d for a, d, _ in bands if a == at)
        s.name(at, 0.96 - (0.96 - low) * depth, words, dy=-0.25)
    s.light = light
    return s


def carbon(c, box, lines, left=220, right=0, ticks=(200, 150, 100, 50, 0), letters=None, axis="shift of the carbon in ppm", width=1.3, **kw):
    """A carbon spectrum: lines are pairs (shift, height from 0 to 1). letters is a string or a list with a name for each line,
    in the order of the list. The height of a carbon line does not count the atoms."""
    s = Sheet(c, box, left, right, "carbon", ticks, axis, CARBON, **kw)
    for k, (at, h) in enumerate(lines):
        s.bar(at, h, width=width)
        if letters:
            s.name(at, h, letters[k])
    return s


def proton(c, box, signals, mhz, left, right, ticks=(), letters=None, areas=False, axis="shift of the proton in ppm", width=1.0, top=0.66, cut=None, **kw):
    """A proton spectrum: signals are figlib Signal(shift, protons, couplings), with
    couplings as pairs (J in Hz, number of neighbours), as ((7.1, 3),). mhz is the frequency of the proton in the magnet
    and width the width of a line in Hz. The tallest line reaches `top`; cut makes tall lines leave the room above it, as a
    share of the tallest. areas draws the steps of the areas with their numbers. letters names each signal."""
    s = Sheet(c, box, left, right, "proton", ticks, axis, PROTON, **kw)
    f = spectra.nmr(signals, mhz, width)
    x, y = spectra.sample(f, left, right)
    most = y.max() * (cut or 1.0)
    y = np.minimum(y / most, 1.0) * top
    c.path([(s.x(a), s.y(b)) for a, b in zip(x, y, strict=True)], color=PROTON, width=1.0)
    total = sum(q.protons for q in signals)
    low = 0.0
    for k, q in enumerate(sorted(signals, key=lambda q: -q.shift)):
        ls = [p for p, _ in q.lines(mhz)]
        a, b = max(ls), min(ls)
        high = max(f(p) for p in ls) / most
        if areas:                                                            # the step of this signal, above the lines
            up = low + 0.14 * q.protons / total
            d = 0.012 * abs(left - right)
            base = top + 0.12
            c.path([(s.x(a + 2 * d), s.y(base + low)), (s.x(a + d), s.y(base + low)), (s.x(b - d), s.y(base + up)), (s.x(b - 2 * d), s.y(base + up))],
                   color="ink", width=0.8)
            c.text((s.x((a + b) / 2), s.y(base + up)), f"{q.protons} H", pos="above", gap=2)
            low = up
        if letters:
            s.name((a + b) / 2, min(high, 1.0) * top, letters[k])
    return s


def two(c, box, kind, spots, across, down, xticks=(), yticks=(), xaxis="shift of the proton in ppm", yaxis="", r=0.11, colour=None):
    """A map of two dimensions. kind is "COSY", "HSQC", "HMBC" or "NOE" and gives the colour. spots are pairs (value across, value
    down). across and down are pairs (value at the left, value at the right) and (value at the top, value at the bottom): the
    larger shift stands at the left and at the bottom. Gives the two functions x and y in centimetres."""
    ink = colour or MAPS[kind][0]
    x0, x1, y0, y1 = box
    fx = lambda v: x0 + (v - across[0]) / (across[1] - across[0]) * (x1 - x0)
    fy = lambda v: y1 + (v - down[0]) / (down[1] - down[0]) * (y0 - y1)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.6)
    for t in xticks:
        c.tick((fx(t), y0), (0, 1), length=5)
        c.label((fx(t), y0), fmt(t), pos="below", size="footnotesize", gap=3.4, tick=True)
    for t in yticks:
        c.tick((x1, fy(t)), (1, 0), length=5)
        c.label((x1, fy(t)), fmt(t), pos="right", size="footnotesize", gap=3.4, tick=True)
    if xaxis:
        c.text(((x0 + x1) / 2, y0 - 0.95), STRUT + xaxis)
    if yaxis:
        c.text((x1, y1), STRUT + yaxis, pos="above", gap=3)
    for a, b in spots:
        c.circle((fx(a), fy(b)), r, color=ink, fill=ink)
    return fx, fy


__all__ = ["Sheet", "carbon", "infrared", "mass", "proton", "two"]
