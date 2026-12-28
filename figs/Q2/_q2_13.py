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
