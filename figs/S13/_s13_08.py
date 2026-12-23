"""Shared by the figures of S13, Chapter 8: the slips of paper with the numbers of 1869, the seven families with one colour
each, a tick and a cross, and balls that stand on each other to be counted."""

import csv
import re
from pathlib import Path

from chb.figlib import FILL, tint

ROOT = Path(__file__).resolve().parents[2]
SEVEN = ["#1D4ED8", "#0D9488", "#4D7C0F", "#A16207", "#C2410C", "#BE123C", "#86198F"]     # the families 1 to 7
GOOD, BAD = "#0F766E", "#BE123C"

with open(ROOT / "data/S13/mendeleev-1871/extract/table-1869.csv", encoding="utf-8", newline="") as _f:
    M1869 = {r["symbol"]: float(r["mass_1869"]) for r in csv.DictReader(_f) if r["symbol"]}

# The highest oxide and the simplest chloride. Oxygen and fluorine have no oxide of this kind.
OXIDE = {"Li": "Li2O", "Be": "BeO", "B": "B2O3", "C": "CO2", "N": "N2O5", "O": "", "F": "", "Na": "Na2O", "Mg": "MgO", "Al": "Al2O3", "Si": "SiO2",
         "P": "P2O5", "S": "SO3", "Cl": "Cl2O7", "K": "K2O", "Ca": "CaO", "Zn": "ZnO", "As": "As2O5", "Se": "SeO3", "Br": ""}
CHLORIDE = {"Li": "LiCl", "Be": "BeCl2", "B": "BCl3", "C": "CCl4", "N": "NCl3", "O": "OCl2", "F": "FCl", "Na": "NaCl", "Mg": "MgCl2", "Al": "AlCl3",
            "Si": "SiCl4", "P": "PCl3", "S": "SCl2", "Cl": "Cl2", "K": "KCl", "Ca": "CaCl2"}
FAMILY = {"Li": 1, "Be": 2, "B": 3, "C": 4, "N": 5, "O": 6, "F": 7, "Na": 1, "Mg": 2, "Al": 3, "Si": 4, "P": 5, "S": 6, "Cl": 7, "K": 1, "Ca": 2,
          "Zn": 2, "As": 5, "Se": 6, "Br": 7, "Cd": 2, "Sn": 4, "Sb": 5, "Te": 6, "I": 7}
LINE = ["Li", "Be", "B", "C", "N", "O", "F", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "K", "Ca"]


def f(formula):
    """Li2O as math, with small numbers."""
    return r"\mathrm{" + re.sub(r"(\d+)", r"_{\1}", formula) + "}"


def mass(symbol):
    return f"{M1869[symbol]:g}"


def slip(c, x, y, symbol, top="", low="", w=1.2, h=1.5, family=None, extra="", dash="solid", width=0.9):
    """A slip of paper with its lower left corner at (x, y): a mass, the symbol, a formula and perhaps a second one. The
    colour is the one of the family, 1 to 7, and no family gives a white slip."""
    ink = SEVEN[family - 1] if family else "muted"
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=tint(ink, 0.82) if family else "white", layer=FILL)
    c.rounded_rect(x, y, x + w, y + h, 0.05, color=ink, width=width, dash=dash)
    rows = [q for q in ((top, "top"), (symbol, "sym"), (low, "low"), (extra, "low")) if q[0]]
    if len(rows) == 1:
        c.label((x + w / 2, y + h / 2), rf"\smash{{\mathrm{{{symbol}}}}}\vphantom{{\mathrm{{H}}}}", pos="center")
        return
    step = h / (len(rows) + 0.15)
    for k, (t, kind) in enumerate(rows):
        q = (x + w / 2, y + h - step * (k + 0.58))
        if kind == "sym":
            c.label(q, rf"\smash{{\mathrm{{{t}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="normalsize")
        else:
            c.label(q, t if kind == "top" else f(t) if t[0].isalpha() else t, pos="center", size="footnotesize", tick=True)


def yes(c, x, y, s=0.16):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + 1.1 * s, y + s)], color=GOOD, width=2.0)


def no(c, x, y, s=0.14):
    c.segment((x - s, y - s), (x + s, y + s), color=BAD, width=2.0)
    c.segment((x - s, y + s), (x + s, y - s), color=BAD, width=2.0)


def pile(c, x, y, n, r=0.24, colour="#15803D", hollow=False):
    """n balls on each other, the first with its lowest point at (x, y). Gives the height of the top."""
    for k in range(n):
        c.circle((x, y + r * (2 * k + 1)), r, color=colour, width=0.9, fill="white" if hollow else tint(colour, 0.55))
    return y + 2 * r * n


def ball(c, x, y, r, colour, k=0.5, width=0.8):
    c.circle((x, y), r, color=colour, width=width, fill=tint(colour, k))


__all__ = ["BAD", "CHLORIDE", "FAMILY", "GOOD", "LINE", "M1869", "OXIDE", "SEVEN", "ball", "f", "mass", "no", "pile", "slip", "yes"]
