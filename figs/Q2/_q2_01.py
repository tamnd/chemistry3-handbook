"""Shared by the figures of Q2, Chapter 1: the numbers of the chapter, the three shapes of ethanol, and the drawing of a form.

The energies come from data/Q2/water-ladder, data/Q2/ethanol-and-ether and data/Q1/atoms-hf. The figures compare their numbers with those
that the text prints. The drawn shapes of ethanol are turns of structures/ethanol.yaml about its C-O bond, and they show no computed place.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _q2 import (BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, by_others, card, computed, frame, lines,
                 measured, num, page, pl, tint)

from chb.figlib import FILL, FULL, MAIN, MARK, figure
from chb.figlib.models import molecule
from chb.figlib.molecules import structure

DATA = Path(__file__).resolve().parents[2] / "data"
KJ = 2625.5            # kJ/mol for one hartree
RT = 8.314 * 298.15 / 1000
RED, BLUE = "#BE123C", "#1D4ED8"


def rows(*path):
    with open(DATA.joinpath(*path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


LADDER = {r["set"]: r for r in rows("Q2", "water-ladder", "extract", "ladder.csv")}
WATER = {k: float(r["energy_Eh"]) for k, r in LADDER.items()}
assert abs(RT - 2.479) < 0.0005 and round(WATER["cc-pvdz"], 5) == -76.02677 and round(-WATER["cc-pvdz"] * KJ) == 199608


def share(gap, twins=1):
    """The share of the upper shape, which exists `twins` times, for a gap in kJ/mol at 25 degrees Celsius."""
    w = twins * math.exp(-gap / RT)
    return w / (1 + w)


ETHANOL = structure("structures/ethanol.yaml")


def ethanol(twist=0.0):
    """The places of ethanol with the hydrogen of O-H turned about the C-O bond by `twist` degrees from the straight shape."""
    from chb.figlib.models import mo
    xyz = np.array(mo.solid(ETHANOL)[1], float)
    a, o, h = xyz[1], xyz[2], xyz[8]
    k, t = (o - a) / np.linalg.norm(o - a), math.radians(twist)
    v = h - o
    xyz[8] = o + v * math.cos(t) + np.cross(k, v) * math.sin(t) + k * (k @ v) * (1 - math.cos(t))
    return xyz


def middle(c, mol, turn, tilt, scale, at, xyz=None, **kw):
    """A molecule with the middle of its drawing at `at`. It gives the places of the atoms on the page."""
    from chb.figlib.models import EYE, mo, view
    xyz = np.array(mo.solid(mol)[1] if xyz is None else xyz, float)
    q = view(xyz - (xyz.max(axis=0) + xyz.min(axis=0)) / 2, turn, tilt)
    q = q[:, :2] * (EYE / (EYE - q[:, 2]))[:, None]
    shift = (q.max(axis=0) + q.min(axis=0)) / 2
    at = np.asarray(at, float) - scale * shift
    molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=at, xyz=xyz - (xyz.max(axis=0) + xyz.min(axis=0)) / 2, **kw)
    return [at + scale * p for p in q]


PARTS = ("Question", "Difference", "Model", "Method", "Allowed error", "Test", "End")


def form(c, x0, y0, x1, y1, entries, colour=INK, name=2.35, mark=None, step=0.4):
    """The form of one page with seven parts, or as many as `entries` has: pairs of a name and its lines of words."""
    card(c, x0, y0, x1, y1, color=colour, fill="white", width=1.0)
    n = sum(max(1, len(w)) for _, w in entries)
    h, y = (y1 - y0) / (n + 0.55 * len(entries)), y1
    for i, (title, words) in enumerate(entries):
        d = h * (max(1, len(words)) + 0.55)
        if i:
            c.segment((x0, y), (x1, y), color="light", width=0.7)
        if mark is not None and i in mark:
            c.polygon([(x0 + 0.03, y - d + 0.02), (x1 - 0.03, y - d + 0.02), (x1 - 0.03, y - 0.02), (x0 + 0.03, y - 0.02)], color=None, fill=tint(FORCE, 0.85),
                      layer=BACK)
        lines(c, x0 + 0.15, y - d / 2, title, pos="right", color=HYBRID)
        for j, w in enumerate(words):
            c.text((x0 + name, y - d / 2 + h * ((len(words) - 1) / 2 - j)), STRUT + w, pos="right", gap=0)
        y -= d
    c.segment((x0 + name - 0.15, y0), (x0 + name - 0.15, y1), color="light", width=0.7)


__all__ = ["BACK", "BAD", "BLUE", "ETHANOL", "FILL", "FORCE", "FULL", "GOOD", "HF", "HYBRID", "INK", "KJ", "LADDER", "MAIN", "MARK", "MEASURED", "PARTS",
           "RED", "RT", "SLOPE", "STRUT", "WATER", "WAVE", "bar", "box", "by_others", "card", "computed", "ethanol", "figure", "form", "frame", "lines", "math",
           "measured", "middle", "molecule", "np", "num", "page", "pl", "rows", "share", "structure", "tint"]
