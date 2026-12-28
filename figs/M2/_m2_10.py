"""The numbers of M2 Chapter 10, on top of the layers of _m2_defects and the graphs of _m2_vac.

    iron(0.06)                  the share of iron by mass in Fe(1-x)O, in percent
    gaps(0.06, 430.7)           density in g/cm3 when places of iron are empty, for a cell with the edge 430.7 pm
    added(0.06, 430.7)          density when all places are full and oxygen is added
    WUESTITE                    six measured crystals: (x, edge in pm, measured density), from data/M2/wustite-cells
    MIXED                       edges of mixed crystals: {"NaCl-KCl": [(share, edge in pm), ...], ...}, from data/M2/mixed-salt
    yttria(0.08)                (share of yttrium among the metal ions, oxygen for one metal ion, percent of empty oxygen places)
"""

import csv
import os

from _m2_vac import *

FE, O, AV = 55.845, 15.999, 0.602214076
HERE = os.path.dirname(os.path.abspath(__file__))
PALE = "#D5D9DE"


def _rows(name):
    with open(os.path.join(HERE, "..", "..", "data", "M2", name, "extract", "cells.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


WUESTITE = [(1 - float(r["iron_per_oxygen"]), 100 * float(r["edge_angstrom"]), float(r["density_measured"])) for r in _rows("wustite-cells") if r["note"] == "sample"]
MIXED = {}
for _r in _rows("mixed-salt"):
    MIXED.setdefault(_r["row"], []).append((float(_r["share"]), 100 * float(_r["edge_angstrom"])))
MIXED["KCl-RbCl"].insert(0, (0.0, MIXED["NaCl-KCl"][-1][1]))


def iron(x):
    return 100 * (1 - x) * FE / ((1 - x) * FE + O)


def gaps(x, a):
    return 4 * ((1 - x) * FE + O) / AV / (a / 100) ** 3


def added(x, a):
    return 4 * (FE + O / (1 - x)) / AV / (a / 100) ** 3


def line_of(points):
    """The best straight line through points (x, y): the value at 0 and the slope."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    slope = sum((p[0] - mx) * (p[1] - my) for p in points) / sum((p[0] - mx) ** 2 for p in points)
    return my - slope * mx, slope


EDGE0, EDGE1 = line_of([(x, a) for x, a, _ in WUESTITE])           # 433.18 pm and -57.3 pm for x = 1


def edge(x):
    return EDGE0 + EDGE1 * x


def yttria(m):
    y = 2 * m / (1 + m)
    return y, 2 - y / 2, 25 * y


def iron_layer(c, x, y, cols, rows, s, empties=(), three=(), between=(), push=None, swap=False):
    """A layer of iron and oxide ions. empties are empty places for iron, three those of ions with three charges, between holds added oxide ions."""
    at = layer(c, x, y, cols, rows, s, "Fe2+", "O2-", faults=dict.fromkeys(empties), push=push, swap=swap, skip=tuple(three))
    for p in three:
        ion(c, *at(*p), "Fe3+", s)
    for p in between:
        ion(c, *at(*p), "O2-", s, colour=OTHERNEG)
    return at


def dot(c, p, ink=TEAL, r=0.11, open_=False):
    """A measured point is a filled dot, an invented one is an open ring."""
    c.circle(p, r, fill="white" if open_ else ink, color=ink, width=1.6 if open_ else 0.8)


def card(c, x, y, w, h, rows, ink=GREY, line=0.5):
    """A small card with lines of words, its middle at (x, y)."""
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=tint(ink, 0.92), color=ink, width=1.1)
    lines(c, x, y + line * (len(rows) - 1) / 2, rows, line=line)


__all__ = ["AMBER", "AV", "BLUE", "EDGE", "EDGE0", "EDGE1", "EV", "FE", "FULL", "GREY", "INK2", "IONS", "JUMP", "KB", "MIXED", "NEG", "OTHER", "OTHERNEG", "PAIR", "PALE", "POS", "RIGHT", "ROSE", "SHAKE", "TEAL", "WRONG", "WUESTITE", "O", "R", "added", "arrow", "card", "cost", "cross", "current", "curve", "density", "dot", "edge", "electron", "empty", "figure", "gain", "gaps", "hook", "ion", "iron", "iron_layer", "layer", "line_of", "lines", "math", "note", "page", "plot", "salt_cube", "share", "table", "tens", "tint", "with_dirt", "words", "yttria"]
