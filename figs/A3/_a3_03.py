"""Shared by the figures of A3, Chapter 3: the model instrument, its hills, and the numbers of the chapter.

The model reads manganese in water. A blank gives 40 counts and trembles by a standard deviation of 2, and each microgram in a litre adds
4 counts. A computed curve asserts the numbers that the text prints. Chance has a fixed seed.
"""

import csv
import math
import pathlib

import numpy as np
from chb.figlib import BACK, FILL, FULL, figure

from _a3 import (
    ANALYTE,
    BLANK,
    DISTURB,
    GREY,
    PART,
    RIGHT,
    STRUT,
    WRONG,
    cross,
    five,
    hatch,
    hook,
    model,
    page,
    tint,
)
from _a3_plot import FINE, INK, Plot, card, power, rect, words

ROOT = pathlib.Path(__file__).resolve().parents[2]
NARROW = 4.77                             # nine tenths of the page, for width=0.9
MB, SB, SLOPE = 40.0, 2.0, 4.0            # counts, counts, counts for one microgram in a litre
Z = 1.6448536269514722                    # five percent of a bell lie above this
LINE = MB + Z * SB                        # 43.29 counts
LIMIT = 2 * Z * SB / SLOPE                # 1.645 micrograms in a litre
SHORT = r"µg/L"
TWENTY = (37.8, 40.4, 42.5, 36.9, 38.7, 38.5, 40.2, 40.3, 37.5, 40.5, 41.4, 43.7, 39.8, 42.3, 39.5, 37.4, 41.1, 37.2, 41.1, 41.0)

assert round(LINE, 1) == 43.3 and round(LIMIT, 1) == 1.6 and round(Z * SB / SLOPE, 2) == 0.82


def above(z):
    """The share of a bell that lies more than z standard deviations above its middle."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def bell(x, middle, sigma, height=1.0):
    return height * np.exp(-((np.asarray(x, float) - middle) ** 2) / (2 * sigma**2))


def seen(amount, sigma=SB, slope=SLOPE):
    """The chance that a glass with this amount is called a signal, with the line for five percent of false alarms."""
    return above(Z - amount * slope / sigma)


def hill(p, middle, sigma, color, height=1.0, width=1.8, pale=0.86, dash="solid"):
    """A bell with a pale body, as far as the frame allows."""
    x = np.linspace(max(p.xs[0], middle - 4 * sigma), min(p.xs[1], middle + 4 * sigma), 160)
    y = bell(x, middle, sigma, height)
    if pale is not None:
        p.c.polygon([p.at(x[0], 0), *[p.at(a, b) for a, b in zip(x, y, strict=True)], p.at(x[-1], 0)], fill=tint(color, pale), color=None, layer=BACK)
    p.points(x, y, color, width, dash=dash)


def tail(p, middle, sigma, a, b, color, height=1.0, how="lines", step=0.16):
    """The part of a bell from a to b, with slanting lines or with dots as its second mark."""
    a, b = max(a, p.xs[0]), min(b, p.xs[1])
    x = np.linspace(a, b, 80)
    p.c.polygon([p.at(a, 0), *[p.at(u, v) for u, v in zip(x, bell(x, middle, sigma, height), strict=True)], p.at(b, 0)], fill=tint(color, 0.72), color=None, layer=FILL)
    x0, x1, y0 = p.u(a), p.u(b), p.frame[1]

    def top(u):
        return p.v(float(bell(p.xs[0] + (u - p.frame[0]) / (p.frame[2] - p.frame[0]) * (p.xs[1] - p.xs[0]), middle, sigma, height)))

    if how == "dots":
        for j in range(40):
            v = y0 + 0.09 + 0.17 * j
            u = x0 + 0.06 + (0.085 if j % 2 else 0)
            while u < x1 - 0.02:
                if v < top(u) - 0.05:
                    p.c.point((u, v), color=color, r=0.75)
                u += 0.17
        return
    start = x0 - 6.0
    while start < x1:
        inside = [(u, y0 + u - start) for u in np.linspace(max(start, x0), x1, 160) if y0 <= y0 + u - start <= top(u)]
        if len(inside) > 1 and inside[-1][0] - inside[0][0] > 0.02:
            p.c.segment(inside[0], inside[-1], color=color, width=0.7)
        start += step


def student(p, free):
    """The number that a value of Student with so many degrees of freedom exceeds with the chance p, on one side."""
    c = math.exp(math.lgamma((free + 1) / 2) - math.lgamma(free / 2)) / math.sqrt(free * math.pi)

    def upper(x):
        u = np.linspace(0, x, 2001)
        y = c * (1 + u * u / free) ** (-(free + 1) / 2)
        return 0.5 - x / 6000 * float(y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

    a, b = 0.0, 40.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if upper(m) > p else (a, m)
    return (a + b) / 2


def table(name):
    """The rows of the file data/A3/NAME as dictionaries."""
    with (ROOT / "data/A3" / name).open() as f:
        return list(csv.DictReader(f))


__all__ = ["ANALYTE", "BACK", "BLANK", "DISTURB", "FILL", "FINE", "FULL", "GREY", "INK", "LIMIT", "LINE", "MB", "NARROW", "PART", "Plot", "RIGHT", "SB", "SHORT", "SLOPE", "STRUT", "TWENTY", "WRONG", "Z",
           "above", "bell", "card", "cross", "figure", "five", "hatch", "hill", "hook", "math", "model", "np", "page", "power", "rect", "seen", "student", "table", "tail", "tint", "words"]
