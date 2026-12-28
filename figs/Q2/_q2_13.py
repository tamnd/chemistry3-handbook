"""Shared by the figures of Q2, Chapter 13: the fifteen programs with their curves and their gaps, a file, and lines as a program prints them.

The numbers come from data/Q2/fifteen-programs. A volume is in cubic angstrom for each atom, an energy in meV for each atom.
"""

import csv
import math
import os
from pathlib import Path

from _q2 import BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, card, frame, lines, num, page, pl, tint

from chb.figlib import FULL, figure

ROOT = Path(__file__).resolve().parents[2]
FOLDER = ROOT / "data" / "Q2" / "fifteen-programs" / "extract"
STUDY = ROOT / "examples" / "Q2" / "folder" / "testdata"
FILL = 1                                    # the layer of a shape that covers others
GPA = 1e9 / 1.602176634e-19 / 1e30           # eV in a cubic angstrom, for one GPa
CRYSTALS = {"Mg": "magnesium", "Al": "aluminium", "Si": "silicon", "Cu": "copper", "Ag": "silver", "Au": "gold"}
GREY = "#E5E7EB"


def rows(name):
    with open(FOLDER / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


CURVE = {(r["program"], r["crystal"]): (float(r["volume_A3"]), float(r["stiffness_GPa"]), float(r["bend"])) for r in rows("curves.csv")}
PAIR = {frozenset((r["program_a"], r["program_b"])): float(r["mean_meV"]) for r in rows("pairs.csv")}
PROGRAMS = sorted({p for p, _ in CURVE if p != "measured"}, key=str.lower)
assert len(PROGRAMS) == 15 and len(PAIR) == 105


def energy(p, v):
    """The energy at the volume v, in meV for each atom, zero at the lowest place."""
    v0, b0, b1 = p
    x = (v0 / v) ** (2 / 3)
    return 1000 * 9 * v0 * b0 * GPA / 16 * ((x - 1) ** 3 * b1 + (x - 1) ** 2 * (6 - 4 * x))


def tt(words):
    """Words as a program prints them."""
    return r"\texttt{" + words.replace("_", r"\_").replace("&", r"\&") + "}"


def file(c, x0, y0, x1, y1, color="muted", fill="white", ear=0.3, width=0.9, dash="solid"):
    """A sheet with a folded corner."""
    c.path([(x0, y0), (x1, y0), (x1, y1 - ear), (x1 - ear, y1), (x0, y1)], closed=True, color=color, fill=fill, width=width, dash=dash, layer=BACK)
    c.path([(x1 - ear, y1), (x1 - ear, y1 - ear), (x1, y1 - ear)], color=color, width=width)


def folder(c, x0, y0, x1, y1, color=FORCE, k=0.9, tab=1.6):
    """A folder with its tab."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0 + tab + 0.25, y1), (x0 + tab, y1 + 0.32), (x0, y1 + 0.32)], closed=True, color=color, fill=tint(color, k), width=1.1, layer=BACK)


def sign(c, x, y, words, color=BAD, r=0.21):
    """A number in a disc."""
    c.circle((x, y), r, color=color, fill=color, width=0.8)
    c.text((x, y), STRUT + words, color="white", size="footnotesize")


__all__ = ["BACK", "BAD", "CRYSTALS", "CURVE", "FILL", "FORCE", "FULL", "GOOD", "GREY", "HF", "HYBRID", "INK", "MEASURED", "PAIR", "PROGRAMS", "SLOPE", "STRUT",
           "STUDY", "WAVE", "bar", "box", "card", "energy", "figure", "file", "folder", "frame", "lines", "math", "num", "page", "pl", "rows", "sign", "tint", "tt"]


MOVES = Path(os.environ["Q2_MOCK"]) if "Q2_MOCK" in os.environ else ROOT / "data" / "Q2" / "small-moves" / "extract"


def moves(name="energies.csv", **want):
    """The rows of data/Q2/small-moves that have these values."""
    with open(MOVES / name, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if all(r[k] == str(v) for k, v in want.items())]


def grid(functional="b3lyp", shape="a", turned=0):
    """The energy in hartree for each level of the grid."""
    return {int(r["level"]): float(r["energy_Eh"]) for r in moves(what="grid", functional=functional, shape=shape, turned=turned)}


ALANINE = Path(os.environ["Q2_ALA"]) if "Q2_ALA" in os.environ else ROOT / "data" / "Q2" / "alanine-shapes" / "extract"
HARTREE, CM, RT = 2625.4996, 0.01196266, 2.479
# our number of a shape, its name in this book, and its name in the study of 2023
SHAPES = (("4", "I", "I"), ("2", "IIa", "IIm"), ("1", "II", "II"), ("3", "III", "III"), ("8", "I′", "I'"), ("7", "III′ (1)", None), ("5", "III′ (2)", None), ("10", "far (1)", None), ("9", "far (2)", None))
FAMILIES = ("I", "II, IIa", "III", "I′", "III′", "far")


def alanine(name):
    with open(ALANINE / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def above(key, table="energies"):
    """The energy of each shape above shape I in kJ/mol, by one column of hartrees."""
    e = {r["shape"]: float(r[key]) for r in alanine(table)}
    return {n: HARTREE * (e[n] - e["4"]) for n, _, _ in SHAPES}


def gibbs(key):
    """The same with the correction to 298 K that GFN2-xTB gives."""
    e, small, warm = above(key), above("GFN2_Eh", "cheap"), above("GFN2_G298_Eh", "cheap")
    return {n: e[n] + warm[n] - small[n] for n in e}


def family(n):
    return {"4": "I", "2": "II, IIa", "1": "II, IIa", "3": "III", "8": "I′", "7": "III′", "5": "III′", "10": "far", "9": "far"}[n]


def shares(energies):
    """The share of each family at 298 K, from pairs of a family and an energy in kJ/mol."""
    w = dict.fromkeys(FAMILIES, 0.0)
    for name, e in energies:
        w[name] += math.exp(-e / RT)
    return {k: v / sum(w.values()) for k, v in w.items()}


def study_shares():
    of = {"I": "I", "IIm": "II, IIa", "II": "II, IIa", "IIIm": "III", "I'": "I′", "I'm": "I′", "III'": "III′", "III'm": "III′"}
    return shares((of.get(r["shape"], "far"), CM * float(r["G298_cm1"])) for r in alanine("study") if r["G298_cm1"])
