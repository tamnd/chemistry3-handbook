"""Shared by the figures of A1, Chapter 7: the exact curve of pM, the claw with six hands as a symbol, the metals, the dye, and the
colours of the flask. Lengths in centimetres (_a1.page).

EDTA is an open ring in amber. With a metal in it the ring is closed. A small dark dot in the ring is a proton. Each metal has
its letters or its own shape, so that the figures read in grey too.
"""

import csv
import math
import random
from pathlib import Path

import numpy as np
from _a1 import ANALYTE, GREY, INDICATOR, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, cross, hook, page, tint
from _a1_05 import burette, dot, draw, drop, flask, graph
from _a1_numbers import LOGK_EDTA, PKA_EDTA, shares

W = 13.46                                                    # the width of a page across the text, in centimetres
CLAW = TITRANT
CA, MG, ZN, AL, FE, NI = ANALYTE, PRODUCT, "#475569", "#7E22CE", "#9A3412", "#4D7C0F"
EDGE, INK, SALT = "#9AA3AF", "#1F2937", "#7C3AED"
RED, VIOLET, BLUE = "#B0204C", "#7B3FA0", "#2456C8"          # the flask with calmagite: wine red, both, blue; our shades
LOGK = {**LOGK_EDTA, "Fe": LOGK_EDTA["Fe(III)"], "Ni": 18.62, "Cd": 16.46}
DYE = {"Mg": 5.69, "Ca": 3.64}                               # log K' of calmagite at pH 10


def alpha(ph):
    """The share of Y4- in all the EDTA that holds no metal."""
    return shares(PKA_EDTA, ph)[-1]


def logk(metal, ph):
    """The logarithm of the conditional constant."""
    return LOGK[metal] + math.log10(alpha(ph))


def free(cm, cy, lk):
    """The free metal in mol/L, from the whole metal cm and the whole EDTA cy: the root of a square equation, with no loss of digits."""
    k = 10.0 ** lk
    b = 1 + k * (cy - cm)
    r = math.sqrt(b * b + 4 * k * cm)
    return 2 * cm / (b + r) if b > 0 else (r - b) / (2 * k)


def pm(v, lk, c0=0.0025, v0=50.0, cy=0.0100):
    """pM after v mL of EDTA with cy mol/L in v0 mL of a metal with c0 mol/L."""
    return -math.log10(free(c0 * v0 / (v0 + v), cy * v / (v0 + v), lk))


def curve(lk, v0=0.0, v1=25.0, **kw):
    """The points (volume, pM), close together near the end at 12.50 mL."""
    vs = np.unique(np.concatenate([np.linspace(v0, v1, 160), 12.5 + np.linspace(-0.6, 0.6, 121)]))
    return [(v, pm(v, lk, **kw)) for v in vs if v0 <= v <= v1]


K10 = logk("Ca", 10)
assert [f"{pm(v, K10):.2f}" for v in (6.25, 12.4, 12.5, 12.6, 25)] == ["2.95", "4.79", "6.48", "8.16", "10.25"]
assert [f"{logk('Ca', p):.2f}" for p in (4, 5, 7, 10)] == ["2.27", "4.26", "7.39", "10.25"]
assert f"{logk('Mg', 10):.2f}" == "8.35" and f"{logk('Mg', 5):.2f}" == "2.36"


def metal(c, x, y, name="Ca", r=0.12, words=None, size="small"):
    """A metal ion. Small ones have a shape: calcium is a full dot, magnesium an open ring, any other one a square."""
    colour = {"Ca": CA, "Mg": MG, "Zn": ZN, "Al": AL, "Fe": FE, "Ni": NI, "Th": INK}.get(name, INK)
    if words:
        c.circle((x, y), r, n=40, fill=tint(colour, 0.78), color=colour, width=1.2)
        c.label((x, y), words, pos="center", gap=0, color=colour, size=size)
    elif name == "Ca":
        c.circle((x, y), r, n=20, fill=colour, color=colour, width=0.6)
    elif name == "Mg":
        c.circle((x, y), r * 0.92, n=20, fill="white", color=colour, width=1.9)
    else:
        q = r * 0.92
        c.polygon([(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)], fill=colour, color=colour, width=0.6)


def ring(c, x, y, r=0.2, holds=None, turn=60, protons=0, colour=CLAW, width=2.0):
    """A small claw. holds is the metal in it, or None for a free one. protons are dark dots on a free claw."""
    if holds:
        c.circle((x, y), r, n=30, fill=tint(colour, 0.86), color=colour, width=width)
        metal(c, x, y, holds, r * 0.55)
        return
    a = math.radians(turn)
    c.arc((x, y), r, turn + 36, turn + 324, n=30, color=colour, width=width)
    for k in range(protons):
        t = a + math.pi + (k - (protons - 1) / 2) * 1.7
        c.circle((x + 0.45 * r * math.cos(t), y + 0.45 * r * math.sin(t)), 0.055, n=12, fill=INK, color=INK, width=0.4)


ORDER = ("O", "O", "N", "N", "O", "O")


def claw(c, x, y, r, words=None, name="Ca", turn=90, protons=(), letters=True, colour=CLAW, width=2.6, size="small", slip=None):
    """A large claw with its six hands along one chain. words is the label of the metal in it, or None. protons are the numbers of the
    hands that hold a proton. slip is a hand that has let go."""
    a = math.radians(turn)
    at = [a + math.radians(30 + 60 * k) for k in range(6)]
    c.arc((x, y), r, turn + 30, turn + 330, n=70, color=colour, width=width)
    if words:
        metal(c, x, y, name, 0.36 * r, words, size)
    for k, t in enumerate(at):
        q = 0.7 * r
        p = (x + q * math.cos(t), y + q * math.sin(t))
        c.segment((x + r * math.cos(t), y + r * math.sin(t)), p, color=colour, width=width * 0.8)
        if words and k != slip:
            c.segment(p, (x + 0.37 * r * math.cos(t), y + 0.37 * r * math.sin(t)), color=GREY, width=1.0, dash="dashed")
        lit = ORDER[k] == "N"
        c.circle(p, 0.17 if letters else 0.09, n=24, fill=tint(CA, 0.8) if lit else "white", color=colour, width=1.0)
        if letters:
            c.text(p, ORDER[k], size="footnotesize", tick=True)
        if k in protons:
            h = (x + 0.36 * r * math.cos(t), y + 0.36 * r * math.sin(t))
            c.circle(h, 0.17, n=20, fill=INK, color=INK, width=0.5)
            c.text(h, "H", size="footnotesize", color="white", tick=True)


def dye(c, x, y, r=0.2, holds=None):
    """A molecule of the dye: a diamond, blue when free, wine red with a line in it when it holds a metal."""
    colour = RED if holds else BLUE
    c.polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], fill=colour, color=INK, width=0.7)
    if holds:
        c.segment((x + 0.5 * r, y + 0.5 * r), (x + 1.05 * r, y + 1.05 * r), color=INK, width=1.0)
        metal(c, x + 1.45 * r, y + 1.45 * r, holds, 0.55 * r if r > 0.2 else 0.1)


def box(c, x0, y0, x1, y1, head="", foot="", r=0.1, fill=None):
    c.rounded_rect(x0, y0, x1, y1, r, color=EDGE, width=0.8, **({"fill": fill} if fill else {}))
    if head:
        c.text(((x0 + x1) / 2, y1 + 0.34), STRUT + head)
    if foot:
        c.text(((x0 + x1) / 2, y0 - 0.36), STRUT + foot, color="mutedtext")


def rows(nx, ny, room):
    """Places in nx columns and ny rows, each moved a little from its corner of the net, the same at each run."""
    x0, y0, x1, y1 = room
    rng = random.Random(7)
    dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    return [(x0 + dx * (i + 0.5 + rng.uniform(-0.14, 0.14)), y0 + dy * (j + 0.5 + rng.uniform(-0.14, 0.14))) for j in range(ny) for i in range(nx)]


def softener(c, answer):
    """The water of the lower village in front of a softener and behind it. One ion stands for 0.1 mmol/L."""
    page(c, 5.3, 2.4)
    order = list("CMCCMCCMCCMCCMCMCCMCMCCMC")
    assert (order.count("C"), order.count("M")) == (16, 9) and 2 * 16 + 2 * 9 == 50
    for x0, head in ((0.1, "in front of the softener"), (8.16, "behind the softener")):
        box(c, x0, 1.35, x0 + 5.2, 5.2, head, fill="#F6FAFD")
    for m, (x, y) in zip(order, rows(5, 5, (0.2, 1.45, 5.2, 5.1)), strict=True):
        metal(c, x, y, {"C": "Ca", "M": "Mg"}[m], 0.14)
    c.text((2.7, 0.98), STRUT + "50 plus charges", color="mutedtext")
    if answer:
        for x, y in rows(10, 5, (8.25, 1.45, 13.27, 5.1)):
            sodium(c, x, y)
        c.text((10.76, 0.98), STRUT + "50 plus charges", color="mutedtext")
    else:
        c.text((10.76, 3.3), "?", size="Large", color="mutedtext")
    c.arrow((5.45, 3.28), (8.0, 3.28), width=1.4)
    c.polygon([(5.85, 2.2), (7.55, 2.2), (7.55, 4.4), (5.85, 4.4)], fill="#F3E3C8", color="#8A6D3B", width=1.2)
    c.text((6.7, 3.55), STRUT + "resin", color="#6B4F1D")
    c.text((6.7, 3.0), STRUT + "with Na$^+$", color="#6B4F1D")
    for x, words, what in ((1.3, "Ca$^{2+}$", "Ca"), (3.9, "Mg$^{2+}$", "Mg"), (6.5, "Na$^+$", "Na")):
        sodium(c, x, 0.32) if what == "Na" else metal(c, x, 0.32, what, 0.14)
        c.text((x + 0.35, 0.32), STRUT + words, pos="right", gap=0, color="mutedtext")
    c.text((8.6, 0.32), STRUT + "one ion for 0.1 mmol/L", pos="right", gap=0, color="mutedtext")


def sodium(c, x, y, r=0.13):
    """A sodium ion: a small violet triangle."""
    c.polygon([(x - r, y - 0.75 * r), (x + r, y - 0.75 * r), (x, y + r)], fill=SALT, color=SALT, width=0.6)


def rivers():
    """The forty rivers in mmol/L: name, calcium, magnesium, hardness, and the plus charges of sodium with potassium."""
    f, out = Path(__file__).resolve().parents[2] / "data/A1/rivers-1963/extract/rivers.csv", []

    def much(r, k, mass):
        return 0.0 if r[k] == "nan" else float(r[k]) / mass
    for r in csv.DictReader(f.open()):
        ca, mg = much(r, "Ca^2+", 40.08), much(r, "Mg^2+", 24.31)
        na = much(r, "Na+", 22.99) + much(r, "K+", 39.10) + much(r, "Na+ and K+", 22.99)
        out.append({"river": r["river"], "ca": ca, "mg": mg, "hard": ca + mg, "na": na})
    assert len(out) == 40
    return out


__all__ = ["AL", "ANALYTE", "BLUE", "CA", "CLAW", "DYE", "EDGE", "FE", "GREY", "INDICATOR", "INK", "K10", "LOGK", "MG", "NI", "PRODUCT", "RED", "RIGHT", "SALT", "STRUT",
           "TITRANT", "VIOLET", "W", "WRONG", "ZN", "alpha", "box", "burette", "claw", "cross", "curve", "dot", "draw", "drop", "dye", "flask", "free", "graph",
           "hook", "logk", "metal", "page", "pm", "ring", "rivers", "rows", "sodium", "softener",
           "tint"]
