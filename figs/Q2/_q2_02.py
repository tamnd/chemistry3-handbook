"""Shared by the figures of Q2, Chapter 2: the tables of the chapter, the colours and names of the methods, a scale with steps of ten, a printed
table and a stack of levels with electrons.

The numbers come from data/Q2/water-ladder, many-levels, few-lifts and small-field.
"""

import csv
import math
from itertools import pairwise
from pathlib import Path

import numpy as np
from _q2 import (BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, by_others, card, computed, frame, lines,
                 measured, num, page, pl, tint)

from chb.figlib import FILL, FULL, MAIN, MARK, figure
from chb.figlib.models import molecule
from chb.figlib.molecules import structure

DATA = Path(__file__).resolve().parents[2] / "data"
KJ = 2625.5            # kJ/mol for one hartree
COLOUR = {"HF": HF, "LDA": SLOPE, "PBE": SLOPE, "B3LYP": HYBRID, "PBE0": HYBRID, "wB97X-D": HYBRID, "MP2": WAVE, "CCSD": WAVE,
          "CCSD(T)": WAVE, "all": INK}
WATER = 263.9          # kJ/mol that come out when one molecule of water is made from its gases: half of the reaction "water" in many-levels/errors.csv


def rows(*path):
    with open(DATA.joinpath(*path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def table(folder, name, volume="Q2"):
    return rows(volume, folder, "extract", name + ".csv")


def method(name):
    return name.replace("wB97X", "ωB97X")


def level(name, basis):
    return method(name) + "/" + basis


def water_map():
    """The place on the map: the error of the energy of making one water molecule from H2 and half of O2, and the dipole moment in debye, if there is one."""
    out = {}
    for r in table("many-levels", "water-map"):
        energy = (float(r["h2o_Eh"]) - float(r["h2_Eh"]) - float(r["o2_Eh"]) / 2) * KJ
        out[r["method"], r["set"]] = energy + WATER, float(r["dipole_h2o_D"]) if r["dipole_h2o_D"] else None
    return out


def apart(heights, least):
    """The heights of some labels, pushed upwards until two of them are at least so far from each other. In the old order."""
    order = sorted(range(len(heights)), key=lambda i: heights[i])
    out = list(heights)
    for a, b in pairwise(order):
        out[b] = max(out[b], out[a] + least)
    return out


def tens(c, axis, k0, k1, at, other, labels=None, size="footnotesize"):
    """Marks and numbers for the powers of ten from k0 to k1 on a drawn axis. `at` gives the place of a logarithm, `other` the height of the axis."""
    for k in range(k0, k1 + 1):
        words = labels.get(k) if labels else None
        p = (at(k), other) if axis == "x" else (other, at(k))
        c.tick(p, (0, 1) if axis == "x" else (1, 0))
        if words is None and labels:
            continue
        words = words or (f"{10 ** k:,}".replace(",", " ") if k >= 0 else f"{10.0 ** k:.{-k}f}")
        c.label(p, words, pos="below" if axis == "x" else "left", size=size, gap=2.6, math=False, tick=True)


def printed(c, x0, y1, widths, head, body, step=0.55, colours=None, headcolour=INK, left=(0,)):
    """A table with a head and some lines. Columns whose number is in `left` begin at the left side, the others are in the middle."""
    x = [x0]
    for w in widths:
        x.append(x[-1] + w)
    n = len(body)
    card(c, x0, y1 - step * (n + 1), x[-1], y1, color="muted", fill="white")
    c.polygon([(x0 + 0.02, y1 - step), (x[-1] - 0.02, y1 - step), (x[-1] - 0.02, y1 - 0.02), (x0 + 0.02, y1 - 0.02)], color=None, fill=tint(headcolour, 0.88), layer=BACK)
    for i, line in enumerate([head, *body]):
        y = y1 - step * (i + 0.5)
        if i:
            c.segment((x0, y + step / 2), (x[-1], y + step / 2), color="light", width=0.7)
        for j, w in enumerate(line):
            colour = colours[i - 1] if colours and i and j == 0 else "ink"
            if j in left:
                c.text((x[j] + 0.12, y), STRUT + w, pos="right", gap=0, color=colour)
            else:
                c.text(((x[j] + x[j + 1]) / 2, y), STRUT + w, color=colour)
    return y1 - step * (n + 1)


def electron(c, x, y, up=True, color=INK, h=0.26):
    c.arrow((x, y - h * (1 if up else -1)), (x, y + h * (1 if up else -1)), color=color, width=1.2)


def levels(c, x, y0, step, pairs, empty, moved=(), gap=0.7, w=0.55, color=INK):
    """A stack of levels: `pairs` full ones and `empty` ones over a gap. `moved` holds (from, to, spin) with the numbers of the levels from the bottom."""
    heights = [y0 + step * i + (gap if i >= pairs else 0) for i in range(pairs + empty)]
    gone = {(a, s) for a, _, s in moved}
    for i, y in enumerate(heights):
        c.segment((x - w, y), (x + w, y), color=INK if i < pairs else "muted", width=1.6)
        for s in (0, 1):
            if i < pairs:
                if (i, s) in gone:
                    c.circle((x - 0.15 + 0.3 * s, y), 0.1, color="muted", width=0.8, dash="dashed", layer=MAIN)
                else:
                    electron(c, x - 0.15 + 0.3 * s, y, s == 0, color)
    for _, b, s in moved:
        electron(c, x - 0.15 + 0.3 * s, heights[b], s == 0, WAVE)
    return heights


__all__ = ["BACK", "BAD", "COLOUR", "DATA", "FILL", "FORCE", "FULL", "GOOD", "HF", "HYBRID", "INK", "KJ", "MAIN", "MARK", "MEASURED", "SLOPE", "STRUT", "WAVE", "apart", "bar",
           "box", "by_others", "card", "computed", "electron", "figure", "frame", "level", "levels", "lines", "math", "measured", "method", "molecule", "np", "num",
           "page", "pl", "printed", "rows", "structure", "table", "tens", "tint", "water_map"]
