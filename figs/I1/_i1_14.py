"""Shared by the figures of I1, Chapter 14: the shares of the countries, the marks for the twelve elements, a small table of the main groups.

The amounts come from the data set industry-2024 (data/I1/industry-2024), the crust from one column of the table of Parker (1967). The numbers
that the text prints are checked here with an `assert`.
"""

import importlib.util
import math
import os

import numpy as np
from _i1_02 import DOWN, GOLD, MARK, UP, WRONG, ion, level, page, step

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, WIDE, models, tint
from chb.figlib import elements as el
from chb.figlib import physics as pl

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("industry_2024", os.path.join(HERE, "..", "..", "data", "I1", "industry-2024", "fetch.py"))
_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_data)

SMALL = "footnotesize"
BLUE, RED, GREY, BROWN, GREEN, VIOLET, INK = "#1D4ED8", "#BE123C", "#6B7280", "#B45309", "#15803D", "#6D28D9", "ink"

# --------------------------------------------------------------------- who digs
SHEET = {"Al": "aluminum", "P": "phosphate", "S": "sulfur", "Li": "lithium", "Ga": "gallium", "He": "helium", "F": "fluorspar", "Sb": "antimony",
         "Sn": "tin", "In": "indium", "I": "iodine", "K": "potash"}
_s = _data.shares()
LAND = {x: _s[k][1] for x, k in SHEET.items()}
SHARE = {x: _s[k][2] for x, k in SHEET.items()}
H = {x: _s[k][3] for x, k in SHEET.items()}
COMES = {x: {"Ga": 1, "In": 1, "He": 1, "S": 1, "I": 0.5, "Sb": 0.5}.get(x, 0) for x in SHEET}                       # comes along with another one
HARD = {"Al": 0, "Sn": 0, "Sb": 0, "In": 1, "F": 1, "Li": 1, "Ga": 2, "He": 2, "P": 3, "K": 3, "I": 3, "S": 3}            # our marks, 0 to 3


def order(a, b, r):
    """The twelve elements with their marks from 0 to 10 for three weights, the highest first."""
    mark = {x: (10 * a * H[x] + 10 * b * COMES[x] + 10 * r * HARD[x] / 3) / (a + b + r) for x in SHEET}
    return sorted(mark.items(), key=lambda p: -p[1])


assert [x for x, _ in order(1, 1, 1)][:4] == ["Ga", "S", "I", "He"] and order(1, 1, 3)[0][0] == "S" and order(1, 0, 0)[-1][0] == "S"
assert [f"{v:.1f}" for _, v in order(1, 0, 1)] == ["8.2", "7.6", "6.2", "5.9", "5.5", "5.0", "4.3", "3.8", "2.8", "1.9", "1.9", "0.7"]

# grams in a tonne of rock [parker1967], and tonnes of the element that were made in 2024
ROCK = {"Al": 82300, "P": 1050, "S": 260, "Li": 20, "Ga": 15, "F": 625, "Sb": 0.2, "Sn": 2, "In": 0.1, "I": 0.5, "K": 20900, "Pb": 12.5}
MADE = {row["sheet"]: float(row["world_2024"]) for row in _data.read("totals.csv")}
LITHIUM = ((2019, 77000, 17.0, 221), (2021, 100000, 22.0, 220), (2024, 240000, 30.0, 125))                              # year, t, reserves in Mt, years
assert all(round(1e6 * m / t) == y for _, t, m, y in LITHIUM)
PHOSPHATE = (288, 323, 308)


# --------------------------------------------------------------------- signs
def text(c, x, y, words, color="ink", pos="center", gap=0, **kw):
    """Words at a point; "$...$" inside them is math."""
    c.text((x, y), words, pos=pos, gap=gap, color=color, **kw)


def label(c, x, y, words, color="ink", pos="right", gap=0, size=SMALL):
    c.text((x, y), words, pos=pos, gap=gap, color=color, size=size)


def lines(c, x, y, *words, step=0.42, pos="right", color="ink", size=SMALL):
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=0, color=color, size=size)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


def box(c, x0, y0, x1, y1, color="muted", fill=None, width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, **kw)


def frame(c, xr, yr, where):
    return pl.Frame(c, xr, yr, box=where)


def dot(c, p, color, r=0.09, fill=None):
    c.circle(tuple(p), r, color=color, fill=fill or color)


def tag(c, x, y, s, color=INK, w=0.36, fill=None):
    """A small square with the symbol of an element."""
    box(c, x - w, y - w, x + w, y + w, color, fill or tint(color, 0.82) if color != INK else fill or "white", 0.9)
    text(c, x, y, s, color)


def person(c, x, y, k=1.0, color=GREY, fill=None):
    """A head and shoulders with the middle of the head at (x, y)."""
    fill = fill or color
    c.circle((x, y), 0.14 * k, color=color, fill=fill, width=0.6)
    t = np.linspace(0, math.pi, 21)
    c.path([(x + 0.25 * k * math.cos(a), y - 0.47 * k + 0.27 * k * math.sin(a)) for a in t], closed=True, color=color, fill=fill, width=0.6)


# --------------------------------------------------------------------- a table of the main groups
MAIN = (("H", "", "", "", "", "", "", "He"), ("Li", "Be", "B", "C", "N", "O", "F", "Ne"), ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"),
        ("K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"), ("Rb", "Sr", "In", "Sn", "Sb", "Te", "I", "Xe"), ("Cs", "Ba", "Tl", "Pb", "Bi", "Po", "At", "Rn"))
GROUPS = (1, 2, 13, 14, 15, 16, 17, 18)


def main_groups(c, x0, y0, w, h, paint=None, size=SMALL, gap=0.25, heads=True):
    """The eight columns with the upper left corner at (x0, y0). paint: {symbol: (line, fill)}. Gives the middle of each cell."""
    paint, spot = paint or {}, {}
    for i, row in enumerate(MAIN):
        for j, s in enumerate(row):
            if not s:
                continue
            x, y = x0 + w * j + (gap if j > 1 else 0), y0 - h * i
            line, fill = paint.get(s, ("muted", "white"))
            box(c, x, y - h, x + w, y, line, fill, 1.2 if s in paint else 0.5)
            if s not in paint:
                text(c, x + w / 2, y - h / 2, s, "muted", size=size)
            spot[s] = (x + w / 2, y - h / 2)
    for s, (line, _) in paint.items():
        text(c, *spot[s], s, line, size=size)
    if heads:
        for j, g in enumerate(GROUPS):
            i = 0 if MAIN[0][j] else 1
            text(c, x0 + w * (j + 0.5) + (gap if j > 1 else 0), y0 - h * i + 0.2, str(g), "muted", size=size)
    return spot


# --------------------------------------------------------------------- ions in space
TETRA = np.array([(0, 1, 0), (math.sqrt(8 / 9), -1 / 3, 0), (-math.sqrt(2 / 9), -1 / 3, math.sqrt(2 / 3)), (-math.sqrt(2 / 9), -1 / 3, -math.sqrt(2 / 3))])


def molecule(c, atoms, bonds, turn=0.0, tilt=0.0, scale=0.6, at=(0.0, 0.0)):
    """Balls and sticks from places in angstroms: atoms [(symbol, place)], bonds [(i, j)]."""
    parts = []
    r = [models.radius(s) for s, _ in atoms]
    p3 = [np.asarray(p, float) for _, p in atoms]
    spot = [models._place(p, turn, tilt, at, scale) for p in p3]
    for i, j in bonds:
        d = np.linalg.norm(p3[j] - p3[i])
        u, v = (models._place(p3[i] + s * (p3[j] - p3[i]), turn, tilt, at, scale)[0] for s in (0.9 * r[i] / d, 1 - 0.9 * r[j] / d))
        parts.append(((spot[i][1] + spot[j][1]) / 2, lambda u=u, v=v: c.segment(u, v, width=1.4)))
    for i, (s, _) in enumerate(atoms):
        p, z, f = spot[i]
        rr = scale * f * r[i]
        parts.append((z, lambda p=p, rr=rr, s=s: el.atom(c, p, s, rr, "symbol" if rr >= 0.17 else "none")))
    models._paint(parts)


def ammonium():
    return [("N", (0, 0, 0))] + [("H", 1.03 * d) for d in TETRA], [(0, k) for k in range(1, 5)]


def dihydrogenphosphate():
    atoms, bonds = [("P", (0, 0, 0))], []
    for k, d in enumerate(TETRA):
        held = k in (0, 1)
        atoms.append(("O", (1.57 if held else 1.50) * d))
        bonds.append((0, len(atoms) - 1))
        if held:
            side = np.array([1, 0, 0.3]) if k == 0 else np.array([0, 1, 0.3])
            side = side - np.dot(side, d) * d
            atoms.append(("H", 1.57 * d + 0.97 * (0.3 * d + 0.954 * side / np.linalg.norm(side))))
            bonds.append((len(atoms) - 2, len(atoms) - 1))
    return atoms, bonds


__all__ = ["BLUE", "BROWN", "COMES", "DOWN", "FILL", "FULL", "GOLD", "GREEN", "GREY", "H", "HARD", "INK", "LAND", "LITHIUM", "MADE", "MAIN", "MARK", "PHOSPHATE", "RED", "ROCK", "SHARE",
           "SHEET", "SMALL", "UNDER", "UP", "VIOLET", "WIDE", "WRONG", "ammonium", "box", "card", "dihydrogenphosphate", "dot", "el", "frame", "ion", "label", "level", "lines",
           "main_groups", "math", "molecule", "np", "order", "page", "person", "pl", "step", "tag", "text", "tint"]
