"""Shared by the figures of A3, Chapter 12: the sums of the chapter, and cups, bottles and vials.

All numbers are a model with a guest X and a second liquid B. The functions assert the numbers that the text prints. Chance has a fixed seed.
"""

import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, figure

from _a3 import (
    ANALYTE,
    BLANK,
    DISTURB,
    GREY,
    RIGHT,
    STRUT,
    WRONG,
    cross,
    dot,
    hatch,
    hook,
    model,
    page,
    tint,
)
from _a3_plot import FINE, INK, Plot, card, power, rect, words

NARROW = 4.77                             # nine tenths of the page, for width=0.9
WATER, B, DYE = "#1D4ED8", "#A16207", "#BE123C"
FOUR = (("sampling", 5.0), ("preparation", 2.0), ("instrument", 0.5), ("standard", 0.2))


def total(*parts):
    """Errors that know nothing of each other add as squares."""
    return math.sqrt(sum(p * p for p in parts))


def left(v1, v2, d, n):
    """The share that stays in the volume v1 after n equal portions that have the volume v2 together."""
    return (v1 / (v1 + d * v2 / n)) ** n


def spoon(p, n):
    """The relative error of a spoon with n grains, when a share p of them is dark."""
    return math.sqrt((1 - p) / (n * p))


assert [round(total(*q), 2) for q in ((5, 2, 0.5, 0.2), (5, 2, 0, 0.2), (5, 1, 0.5, 0.2), (2.5, 2, 0.5, 0.2))] == [5.41, 5.39, 5.13, 3.25]
assert [round(left(50, 15, 5, n), 3) for n in (1, 3, 5)] == [0.4, 0.296, 0.269] and round(math.exp(-1.5), 3) == 0.223
assert round(spoon(0.01, 1000), 2) == 0.31 and round(spoon(0.01, 10000), 2) == 0.10


def cup(c, x, y, w, h, water=None, level=0.8, label=None, tilt=False, film=None):
    """A clear cup with its foot at y and its middle at x. film is the colour of the little that stays when it is poured out."""
    d = 0.1 * w
    side = lambda t: (x - w / 2 + d * (1 - t), x + w / 2 - d * (1 - t))
    if water:
        c.polygon([(side(0)[0], y), (side(0)[1], y), (side(level)[1], y + level * h), (side(level)[0], y + level * h)], fill=water, color=None)
    if film:
        c.polygon([(side(0)[0], y), (side(0)[1], y), (side(0.09)[1], y + 0.09 * h), (side(0.09)[0], y + 0.09 * h)], fill=film, color=None)
    c.path([(side(1)[0], y + h), (side(0)[0], y), (side(0)[1], y), (side(1)[1], y + h)], color=INK, width=1.1)
    if label:
        rect(c, x - 0.24, y + 0.62 * h, x + 0.24, y + 0.62 * h + 0.44, "white", GREY, 0.5)
        words(c, x, y + 0.62 * h + 0.22, label, size=FINE)


def bottle(c, x, y, w=0.9, h=1.7, water=None, level=0.62, cap="#374151", ink=INK):
    """A bottle with its foot at y. cap=None leaves it open."""
    n, s = 0.22 * w, 0.72 * h
    if water:
        rect(c, x - w / 2 + 0.03, y + 0.03, x + w / 2 - 0.03, y + level * h, water)
    c.path([(x - n, y + 0.88 * h), (x - n, y + s + 0.06 * h), (x - w / 2, y + 0.66 * h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.66 * h), (x + n, y + s + 0.06 * h), (x + n, y + 0.88 * h)], color=ink, width=1.1)
    if cap:
        rect(c, x - n - 0.05, y + 0.87 * h, x + n + 0.05, y + h, cap)


def vial(c, x, y, water=None, w=0.42, h=0.9, level=0.55):
    """The small bottle of an instrument."""
    if water:
        rect(c, x - w / 2, y, x + w / 2, y + level * h, water)
    rect(c, x - w / 2, y, x + w / 2, y + 0.8 * h, None, INK, 1.0)
    rect(c, x - 0.36 * w, y + 0.8 * h, x + 0.36 * w, y + h, "#374151")


def machine(c, x, y, w=1.5, h=1.2, colour=RIGHT):
    """An instrument as a box with a screen that shows one peak."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.1, color=INK, width=1.0, fill=tint(colour, 0.75))
    a, b, u, v = x - 0.36 * w, x + 0.36 * w, y + 0.36 * h, y + 0.86 * h
    rect(c, a, u, b, v, "white", INK, 0.6)
    t = np.linspace(0, 1, 40)
    c.path([(a + (b - a) * s, u + 0.06 + (v - u - 0.14) * math.exp(-(((s - 0.55) / 0.08) ** 2))) for s in t], color=colour, width=1.0)


def heap(c, x, y, w, h, fill="#A98A5B", ink="#6B4F2A"):
    """A heap of something with its foot at y."""
    t = np.linspace(0, math.pi, 50)
    c.polygon([(x - w / 2 * math.cos(a), y + h * math.sin(a) ** 1.4) for a in t], fill=tint(fill, 0.35), color=ink, width=0.9)


def bars(c, frame, rows, top, color=ANALYTE, ylabel="", ticks=(), hatched=(), form="{:g}", wide=0.56, fine=False, inside=False):
    """Bars with their numbers above and their names below. rows are (name or list of lines, value)."""
    p = Plot(c, frame, (0, len(rows)), (0, top))
    p.axes((), ticks, "", ylabel)
    for k, (name, v) in enumerate(rows):
        a, b = p.at(k + 0.5 - wide / 2, 0), p.at(k + 0.5 + wide / 2, v)
        if k in hatched:
            hatch(c, *a, *b)
        else:
            rect(c, *a, *b, tint(color, 0.45), color, 1.0)
        words(c, (a[0] + b[0]) / 2, b[1] + (-0.3 if inside else 0.27), form.format(v), size=FINE if fine else "")
        for j, t in enumerate([name] if isinstance(name, str) else name):
            words(c, (a[0] + b[0]) / 2, frame[1] - 0.32 - 0.4 * j, t, size=FINE)
    return p


__all__ = ["ANALYTE", "B", "BACK", "BLANK", "DISTURB", "DYE", "FILL", "FINE", "FOUR", "FULL", "GREY", "INK", "NARROW", "Plot", "RIGHT", "STRUT", "WATER", "WRONG", "bars", "bottle",
           "card", "cross", "cup", "dot", "figure", "hatch", "heap", "hook", "left", "machine", "math", "model", "np", "page", "power", "rect", "spoon", "tint", "total", "vial", "words"]
