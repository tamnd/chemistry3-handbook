"""Shared by the figures of S13, Chapter 6: the prices of the electrons, the shells, bars that stand on the ground, and a fence.

PRICES has the ionization energies in eV, one after the other: NIST Atomic Spectra Database, version 5.12, read on
2026-12-23 as single values. FIRST has the first prices of 54 elements in the table of 1958 (data/P1/moore-1958). A
picture that shows many elements uses FIRST for all of them, and a picture of one atom uses PRICES.
"""

import csv
import math
from pathlib import Path

from chb.figlib import tint

from _s13 import ELECTRON, PROTON, electron

PRICES = {
    "H": (13.5984,),
    "He": (24.5874, 54.4178),
    "Li": (5.3917, 75.6401, 122.4544),
    "Be": (9.3227, 18.2111, 153.8962, 217.7186),
    "B": (8.298, 25.1548, 37.9306, 259.3744, 340.226),
    "C": (11.2603, 24.3831, 47.8878, 64.4935, 392.0906, 489.9932),
    "N": (14.5341, 29.6013, 47.4453, 77.4735, 97.8901, 552.0674, 667.0461),
    "O": (13.6181, 35.1211, 54.9355, 77.4135, 113.899, 138.1189, 739.327, 871.4099),
    "F": (17.4228, 34.9708, 62.708, 87.175, 114.249, 157.1631, 185.1868, 953.8983, 1103.1175),
    "Ne": (21.5645, 40.963, 63.4233, 97.19, 126.247, 157.934, 207.271, 239.097, 1195.8082, 1362.1993),
    "Na": (5.1391, 47.2864, 71.62, 98.936, 138.404, 172.23, 208.504, 264.192, 299.856, 1465.0992, 1648.7023),
    "Mg": (7.6462, 15.0353, 80.1436, 109.2654, 141.33, 186.76, 225.02, 265.924, 327.99, 367.489, 1761.8049, 1962.6639),
    "Al": (5.9858, 18.8285, 28.4476, 119.9924, 153.8252, 190.49, 241.76, 284.64, 330.21, 398.65, 442.005, 2085.9769, 2304.1404),
    "Si": (8.1517, 16.3458, 33.493, 45.1418, 166.767, 205.279, 246.57, 303.59, 351.28, 401.38, 476.273, 523.415, 2437.6581,
           2673.178),
    "P": (10.4867, 19.7695, 30.2026, 51.4439, 65.0251, 220.43, 263.57, 309.6),
    "S": (10.36, 23.3379, 34.86, 47.222, 72.5945, 88.0529, 280.954, 328.794),
    "Cl": (12.9676, 23.8136, 39.8, 53.24, 67.68, 96.94, 114.2013, 348.306),
    "Ar": (15.7596, 27.6297, 40.735, 59.58, 74.84, 91.29, 124.41, 143.4567),
    "K": (4.3407, 31.625, 45.8031, 60.917, 82.66, 99.44, 117.56, 154.87, 175.8174, 503.67),
    "Ca": (6.1132, 11.8717, 50.9132, 67.2732, 84.34, 108.78, 127.21, 147.24, 188.54, 211.275, 591.6),
}
HC = 1239.84198        # eV nm: the energy of one packet of light in eV is this number divided by the wavelength in nm
ROOT = Path(__file__).resolve().parents[2]
with open(ROOT / "data/P1/moore-1958/extract/table-34.csv", encoding="utf-8") as _f:
    _rows = [r for r in csv.DictReader(_f) if r["I"]]
SYMBOL = {int(r["Z"]): r["symbol"] for r in _rows}
FIRST = {int(r["Z"]): float(r["I"]) for r in _rows}
SHELLS = {"H": (1,), "He": (2,)}
SHELLS |= {s: (2, k) for k, s in enumerate("Li Be B C N O F Ne".split(), 1)}
SHELLS |= {s: (2, 8, k) for k, s in enumerate("Na Mg Al Si P S Cl Ar".split(), 1)}
SHELLS |= {"K": (2, 8, 8, 1), "Ca": (2, 8, 8, 2)}
assert [sum(v) for v in SHELLS.values()] == list(range(1, 21))


def fence_after(prices):
    """After how many electrons the price takes its largest leap, and how many times it grows there."""
    leaps = [b / a for a, b in zip(prices, prices[1:], strict=False)]
    k = max(range(len(leaps)), key=leaps.__getitem__)
    return k + 1, leaps[k]


# For each atom with a leap among the prices here, the largest one stands after the outer electrons.
assert all(fence_after(PRICES[s][:8])[0] == SHELLS[s][-1] for s in "Li Be B C N O F Na Mg Al Si P S Cl K Ca".split())
assert fence_after(PRICES["Ar"])[1] < 1.8 and fence_after(PRICES["Ne"][:8])[1] < 2

OUTER, MIDDLE, INNER = tint(ELECTRON, 0.8), tint(ELECTRON, 0.5), ELECTRON      # from pale to dark, so grey print works too
WOOD = "#7C2D12"


def bars(c, box, values, top, groups=None, numbers=None, share=0.72, size="footnotesize", ground=True):
    """Bars from the ground of the box, true to one another: top is the value that fills the box. groups gives the counts
    from the outside, so that each group has its own shade. numbers are the labels over the bars. Gives the middle of the top
    of each bar."""
    x0, y0, x1, y1 = box
    slot = (x1 - x0) / len(values)
    shade = [f for f, n in zip((OUTER, MIDDLE, INNER, INNER), groups or (len(values),), strict=False) for _ in range(n)]
    out = []
    for k, v in enumerate(values):
        x, h = x0 + (k + 0.5) * slot, (y1 - y0) * v / top
        w = share * slot / 2
        c.path([(x - w, y0), (x + w, y0), (x + w, y0 + h), (x - w, y0 + h)], closed=True, color=ELECTRON, width=0.7, fill=shade[k])
        if numbers and numbers[k]:
            c.label((x, y0 + h), numbers[k], pos="above", size=size, gap=1.8, tick=True)
        out.append((x, y0 + h))
    if ground:
        c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    return out


def fence(c, x, y0, y1, words="", dash=False, half=0.16, pos="above"):
    """A fence between two bars: a post with two rails, and its words over it."""
    kind = "dashed" if dash else "solid"
    c.segment((x, y0), (x, y1), color=WOOD, width=2.2, dash=kind)
    for t in (0.7, 0.88):
        y = y0 + t * (y1 - y0)
        c.segment((x - half, y), (x + half, y), color=WOOD, width=1.6)
    if words:
        c.text((x + (0.12 if pos == "above left" else 0), y1), words, pos=pos, color=WOOD, gap=2)


def core(c, x, y, z, r=0.34):
    """A nucleus as one ball with the count of its protons, for pictures where no neutron matters."""
    c.circle((x, y), r, fill=PROTON, color=PROTON, width=0.5)
    c.label((x, y), f"{z}+", pos="center", color="white", size="footnotesize", tick=True)


def crowd(c, x, y, n, radius, hole=0.45, r=0.11, turn=0.0):
    """n electrons in a round cloud around a nucleus, spread evenly by the golden angle. It is a count and shows no paths."""
    c.circle((x, y), radius, color="muted", width=0.5, fill=tint(ELECTRON, 0.93))
    at = []
    for k in range(n):
        q = math.sqrt(hole**2 + (0.86 * radius) ** 2 * (k + 0.7) / n - hole**2 * (k + 0.7) / n)
        a = math.radians(turn + 137.508 * k)
        at.append((x + q * math.cos(a), y + q * math.sin(a)))
        electron(c, *at[-1], r)
    return at


def cross(c, x, y, s=0.3, width=2.4):
    for d in (-1, 1):
        c.segment((x - s, y - d * s), (x + s, y + d * s), color=PROTON, width=width)


def hook(c, x, y, s=0.3, width=2.4):
    """The sign for right, as a pen makes it."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.75 * s), (x + s, y + 0.85 * s)], color="#0F6868", width=width)


def eV(v, digits=3):
    """A price as the text prints it, with this number of digits that count."""
    return f"{v:.{max(0, digits - 1 - math.floor(math.log10(v)))}f}"


__all__ = ["FIRST", "HC", "INNER", "MIDDLE", "OUTER", "PRICES", "SHELLS", "SYMBOL", "WOOD", "bars", "core", "cross", "crowd", "eV", "fence",
           "fence_after", "hook"]
