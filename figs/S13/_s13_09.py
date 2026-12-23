"""Shared by the figures of S13, Chapter 9: the wavelengths of Moseley, the root of the frequency, his line, and the masses.

The wavelengths come from data/P1/moseley-1914 (his tables of 1913 and 1914), in nm. The masses come from elements.yaml. The
frequency f is counted in billions of billions for each second, 1e18 Hz, so f = 0.2998 divided by the wavelength in nm.
"""

import csv
import math
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
LIGHT = 0.299792458          # nm in 1e-18 s
TEAL, AMBER, RED, BLUE, GREY, PLUM = "#0F6868", "#B45309", "#BE123C", "#1D4ED8", "#6B7280", "#86198F"


def _rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


_TABLE = yaml.safe_load((ROOT / "elements.yaml").read_text(encoding="utf-8"))
NUMBER = {e["symbol"]: e["number"] for e in _TABLE}
SYMBOL = {e["number"]: e["symbol"] for e in _TABLE}
MASS = {e["symbol"]: float(e["weight"]["abridged"]) for e in _TABLE if e.get("weight")}
PRINTED = {s: f"{m:.2f}" for s, m in MASS.items()}


def _lines(name, column):
    out = {}
    for r in _rows("data/P1/moseley-1914/extract/" + name + ".csv"):
        text = r[column].strip("()")
        if text:
            out[int(r["N"])] = float(text) / 10
    return out


STRONG = _lines("k-lines", "alpha_1e-8cm")        # the strong line of the K family, nm
WEAK = _lines("k-lines", "beta_1e-8cm")
HEAVY = _lines("l-lines", "alpha_1e-8cm")         # the strong line of the L family, nm
TEN = [20, *range(22, 31)]                        # the ten metals of the plate of 1913


def frequency(nm):
    return LIGHT / nm


def root(nm):
    """The square root of the frequency of a line, in the units of the chapter."""
    return math.sqrt(LIGHT / nm)


def _fit(points):
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return slope, my - slope * mx


_SLOPE, _CUT = _fit([(z, root(STRONG[z])) for z in TEN])
STEP, SHIFT = round(_SLOPE, 4), round(-_CUT / _SLOPE, 2)       # 0.0498 and 1.08, as in the law of the text
assert (STEP, SHIFT) == (0.0498, 1.08)


def on_line(z):
    """The root that the line gives for a proton number."""
    return STEP * (z - SHIFT)


def wave(z):
    """The wavelength in nm that the line gives for a proton number."""
    return LIGHT / on_line(z) ** 2

PROTONS_OF = 29              # copper, the example of the story of one X-ray
