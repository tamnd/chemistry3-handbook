"""Shared by the figures of S14, Chapter 1: the energy of two atoms against their distance, the prices of the bonds, and small
drawings of charges and hands. Energies are in eV for one pair of atoms, distances in pm.

The curves: two hydrogen atoms from data/P1/pachucki-2010, two helium atoms from data/S14/helium-pair. For Cl2 and for two
argon atoms the curves come from a formula with the measured length and depth, and each figure that shows them says so.
The prices are for 25 degrees C, from the heats of formation in the CODATA key values, and for CH4 from NBS Technical Note 270.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _s14 import MARK, MINUS, PLUS, PULL, PUSH, morse, page, two_atoms, well

from chb.figlib import FILL, tint

ROOT = Path(__file__).resolve().parents[2]
EV = 96.48533212                                   # kJ/mol for one eV for each pair
WAVE = 1.239841984e-4                              # eV for one wave in a centimetre
NN = 82.3872350                                    # nN: the force of two unit charges at the distance of one bohr
BOHR = 52.9177210544                               # pm
PASSER = "#6B7280"


def read(path):
    with open(ROOT / "data" / path, encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def spline(xs, ys):
    """The smooth curve through the points, cubic pieces with no bend at the two ends, and its slope."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    h, n = np.diff(x), len(x)
    a, r = np.eye(n), np.zeros(n)
    for i in range(1, n - 1):
        a[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    m = np.linalg.solve(a, r)

    def parts(u):
        i = min(max(int(np.searchsorted(x, u)) - 1, 0), n - 2)
        return i, (x[i + 1] - u) / h[i], (u - x[i]) / h[i]

    def at(u):
        i, p, q = parts(u)
        return float(p * y[i] + q * y[i + 1] + ((p ** 3 - p) * m[i] + (q ** 3 - q) * m[i + 1]) * h[i] ** 2 / 6)

    def slope(u):
        i, p, q = parts(u)
        return float((y[i + 1] - y[i]) / h[i] + ((1 - 3 * p * p) * m[i] + (3 * q * q - 1) * m[i + 1]) * h[i] / 6)

    return at, slope


_h2 = read("P1/pachucki-2010/extract/h2-curve.csv")
hydrogen, _slope = spline([r["d_pm"] for r in _h2], [r["E_kJ_per_mol"] / EV for r in _h2])
H2_LENGTH, H2_DEPTH = 74.144, 4.75                 # the lowest point of the curve
assert [round(hydrogen(d), 2) for d in (50, 74, 120, 200)] == [-2.84, -4.75, -3.10, -0.60]


def push_and_pull(d):
    """On one nucleus of H2, in billionths of a newton: the push of the other nucleus, and the pull of both electrons
    toward the other atom. The push is the rule of two charges. The two together are the slope of the curve, so the pull
    is the rest (theorem of Hellmann and Feynman)."""
    push = NN * (BOHR / d) ** 2
    return push, push + _slope(d) * 1.602176634e-19 * 1e12 * 1e9


assert [tuple(round(v, 1) for v in push_and_pull(d)) for d in (50, 200)] == [(92.3, 58.0), (5.8, 8.2)]
assert abs(np.subtract(*push_and_pull(74.14))) < 0.1 and round(push_and_pull(74.14)[0]) == 42

# Chlorine: the length and the 559.7 waves in a centimetre of its vibration are from the NIST Chemistry WebBook.
CL_LENGTH, CL_PRICE, CL_WAVES = 198.8, 2.514, 559.7
CL_DEPTH = CL_PRICE - 3.7 / EV + CL_WAVES * WAVE / 2                    # the depth for nuclei at rest
_stiff = 34.96885 / 2 * 1.66053907e-27 * (2 * math.pi * 2.99792458e10 * CL_WAVES) ** 2          # N/m
chlorine = morse(CL_LENGTH, CL_DEPTH, math.sqrt(_stiff / (2 * CL_DEPTH * 1.602176634e-19)) * 1e-12)
# Two argon atoms: length and depth from Patkowski and Szalewicz 2010, the form of the curve from Lennard-Jones.
AR_LENGTH, AR_DEPTH = 376.2, 99.351 * WAVE
assert f"{CL_DEPTH:.2f} {AR_DEPTH:.4f}" == "2.51 0.0123"


def argon(d):
    q = (AR_LENGTH / d) ** 6
    return AR_DEPTH * (q * q - 2 * q)


# ------------------------------------------------------------------------------------------- the prices of the bonds
_ATOMS = {"H": 217.998, "F": 79.38, "Cl": 121.301, "Br": 111.87, "I": 106.76, "N": 472.68, "O": 249.18, "C": 716.68}
_MADE = {"H-H": ("HH", 0, 1), "F-F": ("FF", 0, 1), "Cl-Cl": ("Cl Cl", 0, 1), "Br-Br": ("Br Br", 30.91, 1), "I-I": ("II", 62.42, 1),
         "N≡N": ("NN", 0, 1), "O=O": ("OO", 0, 1), "H-F": ("HF", -273.30, 1), "H-Cl": ("H Cl", -92.31, 1), "O-H": ("HHO", -241.826, 2),
         "C-H": ("HHHHC", -74.81, 4)}
PRICE = {}
for _bond, (_parts, _heat, _n) in _MADE.items():
    _list = _parts.split() if " " in _parts else list(_parts)
    PRICE[_bond] = (sum(_ATOMS[s] for s in _list) - _heat) / _n / EV
assert {k: f"{v:.2f}" for k, v in PRICE.items()} == {
    "H-H": "4.52", "F-F": "1.65", "Cl-Cl": "2.51", "Br-Br": "2.00", "I-I": "1.57", "N≡N": "9.80", "O=O": "5.17", "H-F": "5.91", "H-Cl": "4.47",
    "O-H": "4.80", "C-H": "4.31"}
BREAK_WATER, MAKE_WATER = 2 * PRICE["H-H"] + PRICE["O=O"], 4 * PRICE["O-H"]
assert f"{BREAK_WATER:.1f} {MAKE_WATER:.1f} {MAKE_WATER - BREAK_WATER:.1f}" == "14.2 19.2 5.0"


# ------------------------------------------------------------------------------------------------------ small drawings
def sign(c, p, plus, r=0.17):
    """A ball with its charge: plus red, minus blue."""
    colour = PLUS if plus else MINUS
    c.circle(p, r, color=colour, fill=colour, width=0.4)
    s, w = 0.55 * r, max(0.8, 5.5 * 0.55 * r)
    c.segment((p[0] - s, p[1]), (p[0] + s, p[1]), color="white", width=w)
    if plus:
        c.segment((p[0], p[1] - s), (p[0], p[1] + s), color="white", width=w)


def cloud(c, p, r, colour=MINUS, k=0.86):
    c.circle(p, r, color=tint(colour, 0.5), width=0.7, fill=tint(colour, k), layer=FILL)


def molecule(c, p, r, half, colour=MARK, turn=0.0, k=0.8):
    """Two atoms that hold: one shape round two nuclei."""
    u = (half * math.cos(turn), half * math.sin(turn))
    pts = []
    for s, a0 in ((1, -1.05), (-1, math.pi - 1.05)):
        for i in range(25):
            a = turn + a0 + 2.1 * i / 24 * 1.0
            pts.append((p[0] + s * u[0] + r * math.cos(a), p[1] + s * u[1] + r * math.sin(a)))
    c.path(pts, closed=True, color=colour, width=0.8, fill=tint(colour, k))
    for s in (-1, 1):
        c.circle((p[0] + s * u[0], p[1] + s * u[1]), 0.06, color=PLUS, fill=PLUS, width=0.3)


def atom(c, p, r, colour=MARK, k=0.8):
    c.circle(p, r, color=colour, width=0.8, fill=tint(colour, k))
    c.circle(p, 0.06, color=PLUS, fill=PLUS, width=0.3)


def panel(c, x0, y0, x1, y1):
    c.rounded_rect(x0, y0, x1, y1, 0.06, color="light", width=0.8)


def steps(c, x, y, rows, unit, zero=0.0, w=1.9, gap=0.35):
    """A bill as steps. rows is a list of (words, change); each step is a bar from the level before to the level after,
    with an arrow. Up costs, down gives. Gives the list of the levels, in the units of the numbers."""
    level, out = zero, [zero]
    for k, (words, change, colour) in enumerate(rows):
        a, b = y + unit * level, y + unit * (level + change)
        u = x + k * (w + gap)
        c.path([(u, a), (u + w, a), (u + w, b), (u, b)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.82))
        c.segment((u - gap, a), (u + w, a), color="ink", width=1.0)
        c.arrow((u + w / 2, a), (u + w / 2, b), color=colour, width=1.5)
        c.text((u + w / 2, max(a, b)), words, pos="above", gap=3)
        level += change
        out.append(level)
    c.segment((x + len(rows) * (w + gap) - gap - w, y + unit * level), (x + len(rows) * (w + gap) + 0.2, y + unit * level), color="ink", width=1.0)
    return out


__all__ = ["AR_DEPTH", "AR_LENGTH", "BREAK_WATER", "CL_DEPTH", "CL_LENGTH", "H2_DEPTH", "H2_LENGTH", "MAKE_WATER", "MARK", "MINUS", "PASSER",
           "PLUS", "PRICE", "PULL", "PUSH", "argon", "atom", "chlorine", "cloud", "hydrogen", "molecule", "page", "panel", "push_and_pull",
           "read", "sign", "spline", "steps", "tint", "two_atoms", "well", "EV", "WAVE"]
