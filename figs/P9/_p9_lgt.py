"""Shared by the figures of Chapter 13 of P9: the ions of a grain, a catalyst with its three faces, heights with names, tables, the sunlight in bands.

A straight arrow is light, a wavy arrow is no light, and a star means excited. A filled dot is measured, an open ring is invented, and a curve from an
equation has "model" or "computed" beside it.
"""

import csv
import os

from _p9_glo import bold, state, stream, thousands
from _p9_mea import (
    BACK,
    BAD,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    STAR,
    Plot,
    card,
    figure,
    grid,
    hue,
    lines,
    math,
    np,
    page,
    star,
    sun,
    tint,
    wavy,
    words,
)

FINE = "footnotesize"
CABBAGE, ION, ELECTRON, RED, VIOLET = "#7E22CE", "#475569", "#1D4ED8", "#B91C1C", "#6D28D9"
TAKER, GIVER, CAT = "#0E7490", "#9A6B00", "#C2410C"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
WATER = 237.13                           # kJ for a mole of hydrogen from liquid water
FARADAY = 96.48533212


def table(*path):
    with open(os.path.join(DATA, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ceiling():
    """The ends of the bands of sunlight in nm and the largest share in percent that hydrogen can keep, if each photon up to there works."""
    ends, kept, n = [280.0], [0.0], 0.0
    for r in table("P9", "sun-for-water", "extract", "bands.csv"):
        n += float(r["photons_mmol_m2_s"])
        ends.append(float(r["to_nm"]))
        kept.append(100 * n / 2 * WATER / 1000)
    return np.array(ends), np.array(kept)


def disc(c, x, y, r, color, text="", k=0.6, size=FINE, width=0.9):
    c.circle((x, y), r, color=color, fill=tint(color, k), width=width)
    if text:
        words(c, x, y, text, size=size)


def three(c, names, top):
    """Three fields side by side with a head line."""
    for k, s in enumerate(names):
        x = 0.05 + 4.47 * k
        card(c, x, 0.1, x + 4.4, top)
        words(c, x + 2.2, top - 0.4, bold(s))


__all__ = [
    "BACK", "BAD", "CABBAGE", "CAT", "DONE", "ELECTRON", "FARADAY", "FILL", "FINE", "FULL", "GIVER", "GLOW", "GREY", "HEAT", "INK", "ION", "PALE", "RED", "STAR", "TAKER", "VIOLET", "WATER", "Plot", "bold",
    "card", "ceiling", "disc", "figure", "grid", "hue", "lines", "math", "np", "page", "star", "state", "stream", "sun", "table", "thousands", "three", "tint", "wavy", "words",
]
