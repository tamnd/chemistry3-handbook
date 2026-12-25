"""Shared by the figures of A3, Chapter 13: the five groups, the plan with eight runs and its effects, tables in centimetres,
switches, and the simulated clouds.

The numbers that the text prints are asserted here or in the figure that shows them.
"""

import csv
import math
import pathlib
import random
from statistics import mean, stdev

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
    hatch,
    hook,
    model,
    page,
    tint,
)
from _a3_numbers import QUININE
from _a3_plot import FINE, INK, Plot, card, rect, words
from chb.figlib import BACK, FILL, FULL, figure

ROOT = pathlib.Path(__file__).resolve().parents[2]
NARROW = 4.77                             # nine tenths of the page, for width=0.9
A, B = QUININE["A"], QUININE["B"]         # drink A and drink B, five groups, mg/L

# the plan: a plus is the usual position. The rows D to G are products of the rows A, B and C
PLAN = {"A": "++++----", "B": "++--++--", "C": "+-+-+-+-", "D": "++----++", "E": "+-+--+-+", "F": "+--++--+", "G": "+--+-++-"}
SWITCH = {"A": "share of methanol", "B": "warmth of the column", "C": "flow", "D": "wavelength", "E": "another column", "F": "age of the standard", "G": "filter"}
RESULTS = (99.1, 96.3, 97.4, 100.3, 96.0, 99.9, 101.2, 97.4)
CHECK = (52, 48, 51, 47, 52, 49, 51, 48)
TEA = (48.9, 51.2, 50.6, 48.3, 49.5, 46.3, 46.8, 50.4)


def sign(k, run):
    return 1 if PLAN[k][run] == "+" else -1


def effect(k, results):
    """The mean of the four results at plus less the mean of the four at minus."""
    return sum(sign(k, j) * r for j, r in enumerate(results)) / 4


def cloud(n, inside, between, seed, middle=65.0):
    """Two results for each of n groups: a shift of the group for both, and luck for each."""
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        g = rng.gauss(0, between)
        out.append((middle + g + rng.gauss(0, inside), middle + g + rng.gauss(0, inside)))
    return out


def table(c, x0, top, widths, rows, h=0.62, head=True, left=(0,), size=None, lines=True):
    """Rows of words. widths are the columns in centimetres, left the columns that start at their left side. A cell is a
    text, or a pair of a text and a colour, or a function that draws at (x, y). Gives the height of the middle of each row."""
    end, at = x0 + sum(widths), []
    kw = {"size": size} if size else {}
    for i, row in enumerate(rows):
        y, x = top - h * (i + 0.5), x0
        at.append(y)
        for j, (w, cell) in enumerate(zip(widths, row, strict=True)):
            said, color = cell if isinstance(cell, tuple) else (cell, INK)
            if callable(said):
                said(x + w / 2, y)
            elif said:
                if head and i == 0:
                    said = rf"\textbf{{{said}}}"
                if j in left:
                    words(c, x + 0.08, y, said, color, pos="right", **kw)
                else:
                    words(c, x + w / 2, y, said, color, **kw)
            x += w
        if lines and i < len(rows) - 1:
            c.segment((x0, top - h * (i + 1)), (end, top - h * (i + 1)), color=INK if head and i == 0 else tint(GREY, 0.6), width=0.9 if head and i == 0 else 0.4)
    return at


def switch(c, x, y, on=True, color=GREY, w=0.62, h=0.3):
    """A small switch: to the left is the usual position, to the right the changed one."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, color=color, width=1.0, fill="white" if on else tint(color, 0.45), layer=FILL)
    s = -1 if on else 1
    c.circle((x + s * (w / 2 - h / 2), y), h / 2 - 0.02, fill=color if not on else tint(color, 0.35), color=color, width=0.8)


def bottle(c, x, y, color, h=1.6, w=0.7, level=0.75):
    """A bottle that stands on y, with a drink in it."""
    n = w * 0.36
    s = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.62 * h), (x + n / 2, y + 0.8 * h), (x + n / 2, y + h), (x - n / 2, y + h), (x - n / 2, y + 0.8 * h), (x - w / 2, y + 0.62 * h)]
    rect(c, x - w / 2, y, x + w / 2, y + 0.62 * h * level, tint(color, 0.6))
    c.path(s, closed=True, color=INK, width=1.1)


def cup(c, x, y, fill, h=1.3, w=1.2, level=0.7):
    """A cup that stands on y."""
    t, b = w / 2, w / 2 - 0.16
    m = b + (t - b) * level
    c.polygon([(x - b, y), (x + b, y), (x + m, y + h * level), (x - m, y + h * level)], fill=fill, color=None, layer=FILL)
    c.path([(x - t, y + h), (x - b, y), (x + b, y), (x + t, y + h)], color=INK, width=1.3)


assert (round(mean(A), 1), round(mean(B), 1)) == (64.6, 64.5)
SUMS, GAPS = [a + b for a, b in zip(A, B, strict=True)], [a - b for a, b in zip(A, B, strict=True)]
assert (round(stdev(SUMS), 2), round(stdev(GAPS), 2)) == (5.60, 3.13)
INSIDE = stdev(GAPS) / math.sqrt(2)
BETWEEN = math.sqrt((stdev(SUMS) ** 2 - stdev(GAPS) ** 2) / 4)
ONE = math.hypot(INSIDE, BETWEEN)
assert (round(INSIDE, 1), round(BETWEEN, 1), round(ONE, 1)) == (2.2, 2.3, 3.2)
assert [round(effect(k, RESULTS), 2) for k in PLAN] == [-0.35, -1.25, -0.05, 0.10, 0.0, -0.50, 3.35]
assert [round(effect(k, CHECK), 1) for k in PLAN] == [-0.5, 1.0, 3.5, 0, 0.5, 0, 0]
assert [round(effect(k, TEA), 2) for k in PLAN] == [1.5, -0.05, -0.1, 0.65, 0.1, 0.55, -2.85]

__all__ = [
    "ANALYTE",
    "BACK",
    "BETWEEN",
    "BLANK",
    "CHECK",
    "DISTURB",
    "FILL",
    "FINE",
    "FULL",
    "GAPS",
    "GREY",
    "INK",
    "INSIDE",
    "NARROW",
    "ONE",
    "PART",
    "PLAN",
    "RESULTS",
    "RIGHT",
    "ROOT",
    "STRUT",
    "SUMS",
    "SWITCH",
    "TEA",
    "WRONG",
    "A",
    "B",
    "Plot",
    "bottle",
    "card",
    "cloud",
    "cross",
    "csv",
    "cup",
    "effect",
    "figure",
    "hatch",
    "hook",
    "math",
    "mean",
    "model",
    "np",
    "page",
    "random",
    "rect",
    "sign",
    "stdev",
    "switch",
    "table",
    "tint",
    "words",
]
