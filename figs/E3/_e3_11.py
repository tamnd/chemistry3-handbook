"""Shared by the figures of E3, Chapter 11: the measured D values of the curd, the limits of growth, microbes, cartons, hurdles and
scales with powers of ten."""

import math
from itertools import pairwise

import numpy as np
from _e3 import FAT_LIGHT, GREY, INK, PROTEIN, SUGAR, WATER, coil, page, tint, words
from _e3_07 import (
    COMPUTED,
    FULL,
    GUARD,
    WRONG,
    cross,
    dashed,
    dot,
    figure,
    graph,
    hook,
    lines,
    panel,
)
from _e3_plot import card, jar, way
from chb.figlib import BACK, MARK

LIVE, DEAD, SMOKE, ACID = "#15803D", "#9CA3AF", "#78716C", "#7C3AED"
HEAT, COLD = "#B91C1C", "#0369A1"
PALE = "mutedtext"

# ------------------------------------------------------------------------------------------------------ the numbers
# D in curd in minutes, from the rates of Marquez-Gonzalez and colleagues 2022 (data/E3/curd-survivors)
CURD = {"Salmonella": {48: 91.74, 54: 16.05, 60: 4.50, 65: 1.62, 70: 0.80}, "Listeria": {48: 96.15, 54: 23.42, 60: 6.08, 65: 2.32, 70: 0.90}}
# the lowest water activity, the lowest pH and the lowest temperature in degrees Celsius (data/E3/three-limits)
LIMITS = {"S. aureus": (0.83, 4.0, 7.0), "Listeria": (0.92, 4.4, -0.4), "C. botulinum": (0.935, 4.6, 10.0), "Salmonella": (0.94, 3.7, 5.2),
          "E. coli": (0.95, 4.0, 6.5), "Campylobacter": (0.987, 4.9, 30.0)}


def curd_line(name):
    """(slope, intercept) of the line of log10 D against the temperature through all five values."""
    d = CURD[name]
    return np.polyfit(list(d), [math.log10(v) for v in d.values()], 1)


def z_value(name):
    return -1 / curd_line(name)[0]


assert round(z_value("Salmonella"), 1) == 10.7 and round(z_value("Listeria"), 1) == 10.8


def arrhenius(energy, t, t0):
    """The factor by which a reaction with this activation energy in kJ/mol is faster at t than at t0, both in degrees Celsius."""
    return math.exp(energy * 1000 / 8.314 * (1 / (t0 + 273.15) - 1 / (t + 273.15)))


def tens(a, b):
    """Ticks and words for the powers of ten from a to b."""
    return list(range(a, b + 1)), [rf"$10^{{{k}}}$" if k > 1 or k < 0 else str(10**k) for k in range(a, b + 1)]


# ------------------------------------------------------------------------------------------------------- the things
def rod(c, x, y, length=0.5, r=0.12, turn=0.0, color=LIVE, state="live", layer=MARK):
    """A cell as a rod. state: live (filled), rest (pale, with a thin line) or dead (grey, with a cross)."""
    a = math.radians(turn)
    h = length / 2 - r
    u, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.array([x, y])
    pts = [p + h * u + r * (math.cos(t) * u + math.sin(t) * n) for t in np.linspace(-math.pi / 2, math.pi / 2, 12)]
    pts += [p - h * u - r * (math.cos(t) * u + math.sin(t) * n) for t in np.linspace(-math.pi / 2, math.pi / 2, 12)]
    line, k = (DEAD, 0.6) if state == "dead" else (color, 0.35 if state == "live" else 0.88)
    c.polygon([tuple(q) for q in pts], fill=tint(line, k), color=line, width=1.2, layer=layer)
    if state == "dead":
        cross(c, x, y, 0.13, WRONG, 1.4)


def carton(c, x, y, w=1.2, h=1.8, color=WATER, k=0.75):
    """A carton of milk that stands with its middle on (x, y)."""
    a, b = x - w / 2, x + w / 2
    c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], fill="white", color=INK, width=1.2)
    c.polygon([(a, y + 0.25 * h), (b, y + 0.25 * h), (b, y + 0.7 * h), (a, y + 0.7 * h)], fill=tint(color, k), color=None, layer=MARK)
    c.polygon([(a, y + h), (b, y + h), (b - 0.22 * w, y + 1.28 * h), (a + 0.22 * w, y + 1.28 * h)], fill=tint(GREY, 0.8), color=INK, width=1.2)
    c.polygon([(a + 0.22 * w, y + 1.28 * h), (b - 0.22 * w, y + 1.28 * h), (b - 0.22 * w, y + 1.4 * h), (a + 0.22 * w, y + 1.4 * h)], fill="white", color=INK, width=1.0)


def hurdle(c, x, y, h, w=0.9, color=INK, gone=False):
    """A hurdle with two feet and two bars. A hurdle that is gone is drawn with a broken grey line."""
    more = {"dash": "dashed"} if gone else {}
    col = DEAD if gone else color
    for s in (-1, 1):
        c.segment((x + s * w / 2, y), (x + s * w / 2, y + h), color=col, width=2.2, **more)
    if gone:
        c.segment((x - w / 2, y + h - 0.12), (x + w / 2, y + h - 0.12), color=col, width=1.4, **more)
    else:
        c.polygon([(x - w / 2 - 0.08, y + h - 0.26), (x + w / 2 + 0.08, y + h - 0.26), (x + w / 2 + 0.08, y + h), (x - w / 2 - 0.08, y + h)], fill=tint(color, 0.45), color=color, width=1.2, layer=MARK)
        if h > 1.1:
            c.segment((x - w / 2, y + h * 0.5), (x + w / 2, y + h * 0.5), color=color, width=1.4)


def spread(values, gap):
    """Places for words near these heights, with at least this gap between them."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [float(v) for v in values]
    for _ in range(500):
        for i, j in pairwise(order):
            d = gap - (out[j] - out[i])
            if d > 1e-6:
                out[i] -= d / 2
                out[j] += d / 2
    return out


def grid(c, x0, y0, columns, widths, rows, height, heads=0.62):
    """A table with lines under the rows. columns: the heads; rows: lists of cells, each cell a list of lines. (x0, y0) is the upper left corner."""
    total = sum(widths)
    xs = [x0 + sum(widths[:k]) for k in range(len(widths))]
    for x, w, t in zip(xs, widths, columns, strict=True):
        if isinstance(t, str):
            words(c, x + w / 2, y0 - heads / 2, rf"\textbf{{{t}}}")
    y = y0 - heads
    c.segment((x0, y), (x0 + total, y), color=INK, width=1.0)
    for r, h in zip(rows, height, strict=True):
        for k, (x, w, cell) in enumerate(zip(xs, widths, r, strict=True)):
            if callable(cell):
                cell(x + w / 2, y - h / 2)
            elif k == 0:
                lines(c, x + 0.05, y - h / 2, [rf"\textbf{{{t}}}" for t in cell], pos="right")
            else:
                lines(c, x + w / 2, y - h / 2, cell)
        y -= h
        c.segment((x0, y), (x0 + total, y), color=GREY, width=0.5)
    return xs


__all__ = ["ACID", "BACK", "COLD", "COMPUTED", "CURD", "DEAD", "FAT_LIGHT", "FULL", "GREY", "GUARD", "HEAT", "INK", "LIMITS", "LIVE", "MARK", "PALE", "PROTEIN", "SMOKE",
           "SUGAR", "WATER", "WRONG", "arrhenius", "card", "carton", "coil", "cross", "curd_line", "dashed", "dot", "figure", "graph", "grid", "hook", "hurdle", "jar",
           "lines", "math", "np", "page", "panel", "rod", "spread", "tens", "tint", "way", "words", "z_value"]
