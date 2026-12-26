"""Shared by the figures of A3, Chapter 2: the simulated records and the numbers of the chapter.

Each record of the chapter has a fixed seed, so a figure looks the same each time that it is drawn. The noise of a count comes
from the distribution of Poisson, all other white noise from the bell curve.
"""

import csv
import math
import pathlib

import numpy as np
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
from _a3_numbers import share, value
from _a3_plot import FINE, INK, Plot, card, power, rect, words
from chb.figlib import BACK, FILL, FULL, figure

ROOT = pathlib.Path(__file__).resolve().parents[2]
Q, KB = 1.602176634e-19, 1.380649e-23     # C, J/K


def rain(seed, mean, size):
    """Counts of events that know nothing of each other."""
    return np.random.default_rng(seed).poisson(mean, size)


def white(seed, size, s=1.0):
    return np.random.default_rng(seed).normal(0.0, s, size)


def slow(seed, size, memory=0.96):
    """Noise with a memory: each value keeps a part of the one before. Mean 0 and standard deviation 1 over the record."""
    e, y = white(seed, size), np.zeros(size)
    for k in range(1, size):
        y[k] = memory * y[k - 1] + e[k]
    return (y - y.mean()) / y.std()


def unit(y):
    """The same record with mean 0 and standard deviation 1."""
    y = np.asarray(y, float)
    return (y - y.mean()) / y.std()


def error(n, s=0.5, d=0.02):
    """The error of the mean of n readings after one blank, eq:noi-error-of-mean."""
    return np.sqrt(s**2 / n + (n * d / 2) ** 2)


def best(s=0.5, d=0.02):
    return (2 * s**2 / d**2) ** (1 / 3)


def bell(x, middle, sigma, height=1.0):
    return height * np.exp(-((np.asarray(x, float) - middle) ** 2) / (2 * sigma**2))


def window(y, m):
    """The moving mean over m points; m is odd. At the ends the window is cut."""
    h, y = m // 2, np.asarray(y, float)
    return np.array([y[max(0, k - h):k + h + 1].mean() for k in range(len(y))])


def floor():
    """The last three minutes of the record of the weakest standard: minutes and counts."""
    with (ROOT / "data/F5/liquid-chromatogram/extract/standard-0.10.csv").open() as f:
        r = np.array([[float(v) for v in row] for row in list(csv.reader(f))[1:]])
    keep = (r[:, 0] >= 12) & (r[:, 0] <= 15)
    return r[keep, 0], r[keep, 1]


def neighbours(y, n):
    """How far the means of two neighbouring groups of n readings are apart, as the root of the mean square."""
    g = y[: len(y) // n * n].reshape(-1, n).mean(axis=1)
    return float(np.sqrt((np.diff(g) ** 2).mean()))


def drops(c, box, count, seed, r=0.055, color=ANALYTE):
    """count points at places of chance in the box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    for a, b in np.random.default_rng(seed).uniform((x0 + 0.12, y0 + 0.12), (x1 - 0.12, y1 - 0.12), (count, 2)):
        c.circle((float(a), float(b)), r, fill=color, color=None)


def twenty(seed=42, jitter=0.015, fall=0.08, small=1.5, wide=0.15):
    """The lab of the chapter as a simulation: twenty pictures of a dull grey card (share of light 0.20) beside a white strip (0.62).

    jitter is the scatter of the exposure, which card and strip share. fall is what the daylight loses in the ten minutes.
    small and wide are the noise of the value in a square of 10 by 10 and of 300 by 300 points.
    Back come the values of the card in the small and the large square, and of the strip in the large one.
    """
    rng, k = np.random.default_rng(seed), np.arange(20)
    light = (1 + rng.normal(0, jitter, 20)) * (1 - fall * k / 19)
    card_, strip = np.array([value(0.20 * f) for f in light]), np.array([value(0.62 * f) for f in light])
    return card_ + rng.normal(0, small, 20), card_ + rng.normal(0, wide, 20), strip + rng.normal(0, wide, 20)


def fours(y, order=None):
    """The means of five groups of four, in the order of time or in the given order."""
    y = np.asarray(y, float)
    return (y if order is None else y[order]).reshape(5, 4).mean(axis=1)


__all__ = ["ANALYTE", "BACK", "BLANK", "DISTURB", "FILL", "FINE", "FULL", "GREY", "INK", "KB", "PART", "Plot", "Q", "RIGHT", "STRUT", "WRONG", "bell", "best", "card", "cross", "drops",
           "error", "figure", "five", "floor", "fours", "hatch", "hook", "math", "model", "neighbours", "np", "page", "power", "rain", "rect", "share", "slow", "tint", "twenty", "unit", "value", "white", "window", "words"]
