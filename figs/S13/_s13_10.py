"""Shared by the figures of S13, Chapter 10: the sizes, the prices and the shells, and a disc for an atom.

The radii are those of data/S13/covalent-radii (Cordero and co-authors 2008) and the first prices those of data/P1/moore-1958.
Each number that the chapter prints is checked here or in the program of its figure with an `assert`.
"""

import csv
import math
import os

from _s13 import ELECTRON, PROTON, electron

from chb.figlib import elements as el
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
with open(os.path.join(ROOT, "data/S13/covalent-radii/extract/radii.csv"), encoding="utf-8") as _f:
    _rows = list(csv.DictReader(_f))
RADIUS = {r["symbol"]: int(r["radius_pm"]) for r in _rows}                     # pm
SPREAD = {r["symbol"]: float(r["deviation_pm"]) for r in _rows}                # pm, nan where the paper has none
Z = {r["symbol"]: int(r["Z"]) for r in _rows}
with open(os.path.join(ROOT, "data/P1/moore-1958/extract/table-34.csv"), encoding="utf-8") as _f:
    PRICE = {r["symbol"]: float(r["I"]) * 1.000276 for r in csv.DictReader(_f) if r["I"]}     # eV, 1.000276 eV of today for one volt of 1958 (1.23984 over 1.2395)

ROWS = {2: "Li Be B C N O F Ne".split(), 3: "Na Mg Al Si P S Cl Ar".split(), 4: "K Ca Ga Ge As Se Br Kr".split(),
        5: "Rb Sr In Sn Sb Te I Xe".split()}
BETWEEN_KINDS = "B Si Ge As Sb Te".split()
METALS = "Li Be Na Mg Al K Ca Ga Rb Sr In Sn Cs Ba".split()
CLOUD = "#8FA3B0"                      # the electrons of an atom as one pale disc
ALONG, DOWN = "#6D28D9", "#0F6868"     # along a row, down a column
# pm: ions on one scale, from the edges of crystals and 140 for the oxide ion, as in P1, Chapter 8 (figs/P1/_p1_08.py)
ION = {"O": 140, "F": 133, "Na": 99, "Mg": 71, "K": 134, "Cl": 180}

assert [RADIUS[s] for s in ROWS[3]] == [166, 141, 121, 111, 107, 105, 102, 106]
assert [RADIUS[s] for s in ("Li", "Na", "K", "Rb", "Cs", "Fr")] == [128, 166, 203, 220, 244, 260]


def kind(symbol):
    return "metal" if symbol in METALS else "between" if symbol in BETWEEN_KINDS else "nonmetal"


def counts(z):
    """The electrons in the shells, for 1 to 20 electrons."""
    out = []
    for room in (2, 8, 8, 2):
        if z > 0:
            out.append(min(room, z))
        z -= room
    return out


def inner(z):
    """The electrons between the nucleus and the outer shell."""
    return sum(counts(z)[:-1])


assert (inner(11), inner(17), inner(3), inner(19)) == (10, 10, 2, 18)


def disc(c, x, y, r, words="", low="", k=0.55, dash="solid", size="", colour=CLOUD):
    """An atom or an ion as one pale disc of radius r in cm, with a sign in the middle and a number under it."""
    c.circle((x, y), r, fill=tint(colour, k), color="ink", width=0.7, dash=dash)
    if words:
        c.label((x, y + (0.17 if low else 0)), words, pos="center", size=size)
    if low:
        c.label((x, y - 0.2), low, pos="center", size="footnotesize")


def core(c, x, y, z, r=0.27):
    """A nucleus with the number of its plus charges."""
    c.circle((x, y), r, fill=PROTON, color="white", width=0.5)
    c.label((x, y), rf"{z}+", pos="center", color="white", size="footnotesize")


def ring(c, x, y, r, n, start=90.0, colour="muted", size=0.09):
    """One shell: a dashed ring with its electrons. A count, and not a path."""
    c.circle((x, y), r, color=colour, width=0.5, dash="dashed")
    for i in range(n):
        a = math.radians(start + 360.0 * i / n)
        electron(c, x + r * math.cos(a), y + r * math.sin(a), size)


# The colours of the juice of red cabbage by the pH, near those of photos/red-cabbage-nine-tubes. The shades are our choice.
JUICE = {1: "#C4202A", 3: "#C02A62", 5: "#A03A8C", 7: "#3F6FA0", 8: "#33509A", 9: "#2B6B62", 10: "#3C9250", 11: "#93B02A", 13: "#DDB11E"}


def cup(c, x, y, w, h, colour, full=0.7, low="", strong=0.12):
    """A clear cup with its lower left corner at (x, y), a little wider at the top, with a liquid up to the part full."""
    lean = 0.13 * w

    def side(t):
        return lean * t

    c.path([(x, y), (x + w, y), (x + w + side(full), y + full * h), (x - side(full), y + full * h)], closed=True, color=None,
           fill=tint(colour, strong))
    c.path([(x - lean, y + h), (x, y), (x + w, y), (x + w + lean, y + h)], color="ink", width=0.9)
    if low:
        c.text((x + w / 2, y - 0.3), low, pos="center")


def heap(c, x, y, balls, r=0.3, letters=False):
    """Touching balls: balls is a list of (symbol, dx, dy) with dx and dy in ball radii."""
    for s, dx, dy in balls:
        k = 0.72 if s == "H" else 1.0
        el.atom(c, (x + dx * r, y + dy * r), s, r=r * k, show="symbol" if letters else "mark", size="scriptsize" if letters else "footnotesize")


__all__ = ["ALONG", "BETWEEN_KINDS", "CLOUD", "DOWN", "ELECTRON", "ION", "JUICE", "METALS", "PRICE", "PROTON", "RADIUS", "ROWS", "SPREAD", "Z", "core",
           "counts", "cup", "disc", "heap", "inner", "kind", "ring"]
