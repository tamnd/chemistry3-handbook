"""Shared by the figures of B2, Chapter 3: the cells, the phosphates, the muscle of three rules, and the drawing of a phosphate.

The numbers come from data/B2/three-cells and data/B2/phosphates. The functions assert the numbers of the text, so a change
of one of them stops the figures.
"""

import csv
import math
from pathlib import Path

from _b2 import GIBBS, GREY, PHOSPHATE, PROTON, RIGHT, STRUT, WRONG, adp, atp, cross, hook, page, phosphate
from _b2_numbers import BODY, R, real
from _b2_plot import FINE, INK, Plot, card, number, power, rect, words
from chb.figlib import BACK, FILL, FULL, figure, tint

NARROW, LESS = 4.77, 5.035                # nine tenths of the page, and 95 percent
HEAT, WATER, METAL, STORE, OXYGEN = "#BE123C", "#2563EB", "#4D7C0F", "#B45309", "#B91C1C"
RT = R * BODY
STANDARD = -30.5
DATA = Path(__file__).parents[2] / "data/B2"


def _rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


CELLS = {r["cell"]: tuple(float(r[k]) for k in ("ATP_mmol_per_L", "ADP_mmol_per_L", "phosphate_mmol_per_L")) for r in _rows("three-cells/extract/cells.csv")}
PRICES = {r["phosphate"]: float(r["standard_kJ_per_mol"]) for r in _rows("phosphates/extract/phosphates.csv")}


def near(x, y, digits):
    assert round(x, digits) == y, (x, y)


def quotient(t, d, p):
    """The quotient of ATP in mol/L, from ATP, ADP and phosphate in mmol/L."""
    return d * p / t / 1000


def fall(t, d, p):
    """What ATP can pay, in kJ/mol."""
    return real(STANDARD, (d, p), (t,))


REST = math.exp(-STANDARD / RT)
near(REST / 1e5, 1.4, 1)
for _cell, _q, _g in (("E. coli in glucose", 1.17e-3, -47.9), ("red blood cell", 7.6e-5, -55.0), ("tired", 5e-3, -44.2)):
    assert abs(quotient(*CELLS[_cell]) / _q - 1) < 0.01
    near(fall(*CELLS[_cell]), _g, 1)

# the muscle of the three rules: creatine kinase at rest, nothing else makes ATP
CREATINE, EVEN = 42.0, 166.0              # mmol/L in all, and the constant of the step at pH 7
ATP0, PCR0 = 8.2, 0.85 * 42.0
ADP0 = ATP0 * (CREATINE - PCR0) / PCR0 / EVEN


def muscle(used):
    """ATP, free ADP and phosphocreatine in mmol/L after `used` mmol/L of phosphate groups."""
    every, total = ATP0 + ADP0, ATP0 + PCR0 - used
    lo, hi = max(0.0, total - CREATINE) + 1e-12, min(every, total) - 1e-12
    for _ in range(200):
        m = (lo + hi) / 2
        if m * (CREATINE - (total - m)) > EVEN * (total - m) * (every - m):
            hi = m
        else:
            lo = m
    return lo, every - lo, total - lo


for _t, _want in ((0, (8.20, 0.01, 35.7)), (5, (8.16, 0.05, 20.7)), (10, (7.92, 0.29, 6.0))):
    for _x, _y, _n in zip(muscle(3 * _t), _want, (2, 2, 1), strict=True):
        near(_x, _y, _n)


def model(c, x, y, said="invented", pos="left"):
    words(c, x, y, said, GREY, pos=pos)


# ---- drawings with letters: an atom is a letter on a white disc, a bond is a line between two of them
INKS = {"P": PHOSPHATE, "O": OXYGEN, "H": INK, "N": "#1D4ED8", "C": INK}


def atom(c, x, y, symbol, colour=None, r=0.2, size=None):
    """The letter of an atom with a white ground, so that the bonds end before it."""
    ink = colour or INKS.get(symbol, INK)
    c.circle((x, y), r, fill="white", color=None)
    c.text((x, y), symbol, color=ink, gap=0, **({"size": size} if size else {}))


def bond(c, p, q, order=1, colour=INK, width=1.1, a=0.21, b=0.21, dash="solid"):
    """A bond from the middle of one letter to that of the other. a and b are the free ends."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for s in ((0,) if order == 1 else (-0.055, 0.055)):
        c.segment((p[0] + a * u[0] - s * u[1], p[1] + a * u[1] + s * u[0]), (q[0] - b * u[0] - s * u[1], q[1] - b * u[1] + s * u[0]), color=colour, width=width, dash=dash)


def minus(c, x, y, r=0.105, colour=HEAT):
    """One negative charge."""
    c.circle((x, y), r, fill="white", color=colour, width=0.9)
    c.segment((x - 0.6 * r, y), (x + 0.6 * r, y), color=colour, width=1.0)


def pair(c, x, y, turn, r=0.05, half=0.09, colour="#1D4ED8"):
    """A free pair of electrons at (x, y); its two dots stand across the direction `turn` in degrees."""
    t = math.radians(turn + 90)
    for s in (-1, 1):
        c.circle((x + s * half * math.cos(t), y + s * half * math.sin(t)), r, fill=colour, color=None)


def bent(c, p, q, bow, colour="#1D4ED8", width=1.3):
    """A curved arrow for two electrons from p to q. bow is how far it stands out to the left of the way."""
    d = math.dist(p, q)
    n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    m = ((p[0] + q[0]) / 2 + 2 * bow * n[0], (p[1] + q[1]) / 2 + 2 * bow * n[1])
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (k / 24 for k in range(25))]
    c.path(pts, color=colour, width=width, arrow="->")


def drop(c, x, y, turn=0.0, r=0.1):
    """A molecule of water: a red disc with two small white ones. turn is where its hydrogens look, in degrees."""
    for s in (-52, 52):
        t = math.radians(turn + s)
        c.circle((x + 1.15 * r * math.cos(t), y + 1.15 * r * math.sin(t)), 0.62 * r, fill="white", color=GREY, width=0.6)
    c.circle((x, y), r, fill=tint(OXYGEN, 0.35), color=OXYGEN, width=0.6)


def chain(c, x, y, s=1.6, v=0.74, count=3, link="O", tail="O", word="adenosine", names=True, charges=True):
    """A chain of phosphates that lies: the word at the left, `count` phosphorus atoms, and an oxygen after each. x is the oxygen
    after the word. link is the group between the last two phosphorus atoms. Gives the places by name: P1, O1 (after P1), U1, D1."""
    at = {"O0": (x, y)}
    for k in range(1, count + 1):
        px = x + (k - 0.5) * s
        at |= {f"P{k}": (px, y), f"O{k}": (px + 0.5 * s, y), f"U{k}": (px, y + v), f"D{k}": (px, y - v)}
    wide = 0.155 * len(word) + 0.35
    if word:
        c.rounded_rect(x - 0.45 - wide, y - 0.3, x - 0.45, y + 0.3, 0.14, fill=tint(GREY, 0.86), color=GREY, width=0.9)
        words(c, x - 0.45 - wide / 2, y, word)
        c.segment((x - 0.45, y), (x - 0.2, y), color=INK, width=1.1)
    for k in range(1, count + 1):
        p = at[f"P{k}"]
        r = 0.34 if k == count - 1 and link != "O" else 0.21
        bond(c, p, at[f"O{k - 1}"], b=0.34 if k == count and link != "O" else 0.21)
        bond(c, p, at[f"O{k}"], b=r)
        bond(c, p, at[f"U{k}"], 2)
        bond(c, p, at[f"D{k}"])
    for name, q in at.items():
        kind = "P" if name[0] == "P" else "O"
        if name == f"O{count - 1}" and link != "O":
            atom(c, *q, link, INK, 0.3)
        elif name == f"O{count}":
            atom(c, *q, tail)
        else:
            atom(c, *q, kind)
        if charges and name[0] == "D":
            minus(c, q[0] + 0.27, q[1] - 0.13)
        if charges and name == f"O{count}" and tail == "O":
            minus(c, q[0] + 0.27, q[1] + 0.17)
    if names:
        for k, g in zip(range(count, 0, -1), ("gamma", "beta", "alpha")[3 - count if count == 3 else 1:], strict=False):
            words(c, at[f"P{k}"][0], y + v + 0.42, rf"$\{g}$", PHOSPHATE)
    return at


__all__ = [
    "ADP0",
    "ATP0",
    "BACK",
    "CELLS",
    "CREATINE",
    "FILL",
    "FINE",
    "FULL",
    "GIBBS",
    "GREY",
    "HEAT",
    "INK",
    "LESS",
    "METAL",
    "NARROW",
    "OXYGEN",
    "PCR0",
    "PHOSPHATE",
    "PRICES",
    "PROTON",
    "REST",
    "RIGHT",
    "RT",
    "STANDARD",
    "STORE",
    "STRUT",
    "WATER",
    "WRONG",
    "Plot",
    "adp",
    "atom",
    "atp",
    "bent",
    "bond",
    "card",
    "chain",
    "cross",
    "drop",
    "fall",
    "figure",
    "hook",
    "minus",
    "model",
    "muscle",
    "near",
    "number",
    "page",
    "pair",
    "phosphate",
    "power",
    "quotient",
    "rect",
    "tint",
    "words",
]
