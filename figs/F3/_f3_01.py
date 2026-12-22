"""Shared by the figures of F3, Chapter 1: the colours, the stacks of student B. G., the class, and the density of water.

STACKS is Table 1 of Youden 1984 (page 26): the first page number, the page number after the stack, and the thickness of
the stack in mm. CLASS is data/F3/youden-sp672/extract/paper.csv, and WATER is data/F3/nist-water-density. Each number
that the text gives for them is checked here with an `assert`.
"""

import csv
import math
import os

from chb.figlib import physics as ph
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter, the same as in Chapters 3 and 4. All have 4:1 or more on white.
READ = "#4C7391"         # what is read from a scale, grey-blue
MEAN = "#B3471B"         # the point that a figure is about, red-brown
SPREAD = "#5B3E8C"       # a width, violet
LATER = "#8A5A00"        # the second case, brown

STACKS = [(67, 387, 12.4), (41, 459, 16.4), (23, 549, 20.0), (35, 521, 18.5)]
SHEETS = [(b - a) // 2 for a, b, _ in STACKS]
SHEET_MM = [round(t / n, 4) for (_, _, t), n in zip(STACKS, SHEETS, strict=True)]
assert SHEETS == [160, 209, 263, 243]
assert [f"{v:.4f}" for v in SHEET_MM] == ["0.0775", "0.0785", "0.0760", "0.0761"]
assert f"{sum(SHEET_MM) / 4:.4f}" == "0.0770"

with open(os.path.join(ROOT, "data", "F3", "youden-sp672", "extract", "paper.csv"), newline="", encoding="utf-8") as _f:
    CLASS = {r["student"]: [float(r[f"trial_{k}_mm"]) for k in (1, 2, 3, 4)] for r in csv.DictReader(_f)}
assert len(CLASS) == 24 and CLASS["G"] == SHEET_MM
_all = [v for row in CLASS.values() for v in row]
assert (len(_all), min(_all), max(_all)) == (96, 0.0466, 0.0864)

_w = ph.read_table(os.path.join(ROOT, "data", "F3", "nist-water-density", "extract", "density-40.csv"))
WATER = {round(t): d for t, d in zip(_w["t_C"], _w["density_kg_m3"], strict=True)}
VOLUME = {t: 100 / (WATER[t] / 1000) for t in (10, 20, 30)}          # mL, for 100.0 g
assert [f"{VOLUME[t]:.2f}" for t in (10, 20, 30)] == ["100.03", "100.18", "100.44"]
assert [f"{WATER[t]:.2f}" for t in (10, 20, 30)] == ["999.70", "998.21", "995.65"]
assert (f"{WATER[18]:.2f}", f"{WATER[25]:.2f}") == ("998.60", "997.05")

COIN = 7.52                                              # g, a new coin of one euro, the mean of 2000 (Shkedy 2006)
U_STEP = 1 / math.sqrt(12)                               # the standard uncertainty of a step of 1
assert f"{U_STEP:.2f}" == "0.29" and round(COIN) == 8 and f"{8 - COIN:.2f}" == "0.48"


def display(c, x, y, words, w=1.7, h=0.8, colour=READ, size="small"):
    """A display with its number; (x, y) is the middle."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=0.9, fill=tint(colour, 0.82))
    c.label((x, y), words, pos="center", math=False, size=size)


__all__ = ["CLASS", "COIN", "U_STEP", "display", "LATER", "MEAN", "READ", "SHEETS", "SHEET_MM", "SPREAD", "STACKS", "VOLUME", "WATER", "math", "tint"]
