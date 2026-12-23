"""Shared by the figures of S14, Chapter 9: the two holds (a thick line inside a molecule, teal dots between two molecules), the
table of boiling points, the cloud of an atom that leans, and bars with their numbers.

A unit is a centimetre on the page and an angstrom in space. Energies are in eV for one bond or for one molecule. The boiling
points are read from data/P1/rossini-1952; those that come from another source stand here with its name.
"""

import csv
import math
import os
import random

import numpy as np
from _s14 import MARK, MINUS, PLUS
from _s14_06 import built

from chb.figlib import FILL, models, molecules, tint
from chb.figlib import chem as ch

HOLD = MARK                                        # the force between molecules: always dots
HOT, COLD = "#B45309", "#1D4ED8"
GOOD, BAD = "#15803D", "#BE123C"
F, CAL = 96.485, 4.184                             # kJ/mol for 1 eV, J for 1 cal
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def _table():
    """{name: (degrees Celsius, eV for one molecule or None)}"""
    with open(os.path.join(ROOT, "data", "P1", "rossini-1952", "extract", "boiling-points.csv"), encoding="utf-8") as f:
        return {r["name"]: (float(r["t_C"]), float(r["dH_kcal_mol"]) * CAL / F if r["dH_kcal_mol"] else None) for r in csv.DictReader(f)}


BOIL = _table()
# From the NIST Chemistry WebBook (linstrom2026), and iodine from robie1995.
MORE = {"neon": -246.0, "decane": 174.0, "ethene": -104.1, "2,2-dimethylbutane": 49.7, "bromine": 59.3, "iodine": 184.5}


def celsius(name):
    return MORE[name] if name in MORE else BOIL[name][0]


def leave(name):
    """The price to take one molecule out of the liquid at its boiling point, in eV."""
    return BOIL[name][1]


# The prices of the text. A bond is an average price; for a molecule of two atoms it is its own.
WATER = (285.830 - 241.826) / F                    # at 25 degrees Celsius (cox1989)
OH, CH, NN, CLCL = 4.80, 4.31, 9.80, 2.51
assert round(WATER, 3) == 0.456 and round(leave("methane"), 3) == 0.085 and round(leave("nitrogen"), 3) == 0.058
assert round(leave("chlorine"), 2) == 0.21 and round(2 * OH / WATER) == 21 and round(leave("argon"), 3) == 0.068
MINUS_SIGN = "−"


def deg(x, unit=True):
    """A temperature for a word: a real minus sign, and the unit."""
    n = math.floor(x + 0.5)
    return (r"$-$" if n < 0 else "") + str(abs(n)) + (" °C" if unit else "")


# ------------------------------------------------------------------------------------------ the two holds
def hold(c, p, q, r=0.035, step=0.14, colour=HOLD):
    """The force between two molecules: a row of dots from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = max(2, round(float(np.linalg.norm(q - p)) / step))
    for k in range(n + 1):
        c.circle(p + (q - p) * k / n, r, n=16, color=colour, fill=colour, width=0.2)


def sticks(c, p, atoms, bonds, turn=0.0, scale=1.0, r=None, width=3.0, show="symbol", colour="ink"):
    """A flat molecule with its bonds as thick lines. atoms has (symbol, x, y). Gives the places."""
    r = r or {"H": 0.2}
    a = math.radians(turn)
    at = [(p[0] + scale * (x * math.cos(a) - y * math.sin(a)), p[1] + scale * (x * math.sin(a) + y * math.cos(a))) for _, x, y in atoms]
    for i, j in bonds:
        c.segment(at[i], at[j], color=colour, width=width)
    for (s, _, _), q in zip(atoms, at, strict=True):
        ch.atom(c, q, s, r=r.get(s, 0.26), show=show)
    return at


_A = math.radians(104.5 / 2)
WATER_FLAT = [("O", 0, 0), ("H", -0.62 * math.sin(_A), -0.62 * math.cos(_A)), ("H", 0.62 * math.sin(_A), -0.62 * math.cos(_A))]


# ------------------------------------------------------------------------------------------ many molecules
def packed(box, apart, seed, hole=None):
    """Places that fill a box as a liquid does: near each other and without order. A random start is pushed apart."""
    rng, (x0, y0, x1, y1) = np.random.default_rng(seed), box
    area = (x1 - x0) * (y1 - y0) - (math.pi * hole[2] ** 2 if hole else 0)
    n = round(1.02 * area / (0.866 * apart ** 2))
    p = rng.uniform((x0, y0), (x1, y1), (n, 2))
    for _ in range(600):
        d = p[:, None] - p[None]
        r = np.hypot(d[..., 0], d[..., 1]) + np.eye(n) * 9e9
        p += (d / r[..., None] * np.clip(apart - r, 0, None)[..., None]).sum(1) * 0.35
        if hole:
            e = p - np.array(hole[:2])
            s = np.hypot(*e.T)
            p += e / s[:, None] * np.clip(hole[2] - s, 0, None)[:, None]
        p = np.clip(p, (x0, y0), (x1, y1))
    return [tuple(q) for q in p]


def waters(c, places, r, seed, show="none"):
    """A molecule of water at each place, turned at random."""
    rnd = random.Random(seed)
    for p in places:
        ch.molecule(c, p, "H2O", r=r, turn=360 * rnd.random(), show=show)


# ------------------------------------------------------------------------------------------ an atom that leans
def cloud(c, at, r=0.95, lean=0.0, turn=0.0, signs=True, colour="#475569", steps=9, nucleus=0.07, size="small"):
    """The electrons of an atom as a cloud, darker where more of them are, and its nucleus. lean from 0 to 1 moves the dark
    part toward `turn` degrees; then the two ends have their signs."""
    a = math.radians(turn)
    u = np.array([math.cos(a), math.sin(a)])
    at = np.asarray(at, float)
    for k in range(steps):
        s = 1 - k / steps
        c.circle(at + lean * 0.55 * r * (1 - s) * u + lean * 0.1 * r * u, r * s, n=72, color=None, fill=tint(colour, 0.86 - 0.42 * (k / steps) ** 1.2), layer=FILL)
    c.circle(at + lean * 0.1 * r * u, r, n=96, color=colour, width=0.6)
    c.circle(at, nucleus, n=24, color=PLUS, fill=PLUS, width=0.3)
    if signs and abs(lean) > 0.05:
        for s, k in (("-", 1), ("+", -1)):
            sign(c, at + k * (0.72 if k > 0 else 0.62) * r * u, s)


def sign(c, p, s, r=0.17):
    """A sign of a charge in a white ball with a coloured edge."""
    colour = MINUS if s == "-" else PLUS
    c.circle(p, r, n=32, fill="white", color=colour, width=1.0)
    c.segment((p[0] - 0.55 * r, p[1]), (p[0] + 0.55 * r, p[1]), color=colour, width=1.2)
    if s == "+":
        c.segment((p[0], p[1] - 0.55 * r), (p[0], p[1] + 0.55 * r), color=colour, width=1.2)


# ------------------------------------------------------------------------------------------ bars, marks
def bar(c, x, y, long, high=0.42, colour=MARK, words=None, k=0.35, least=0.0):
    """A bar to the right from (x, y), its middle at the height y, with words after its end."""
    c.polygon([(x, y - high / 2), (x + max(long, least), y - high / 2), (x + max(long, least), y + high / 2), (x, y + high / 2)], fill=tint(colour, k), color=colour, width=0.8)
    if words:
        c.text((x + max(long, least) + 0.12, y), words, pos="right", gap=0, size="small")


def tick(c, p, good=True, s=0.28):
    if good:
        c.path([(p[0] - s, p[1]), (p[0] - 0.25 * s, p[1] - 0.75 * s), (p[0] + s, p[1] + 0.9 * s)], color=GOOD, width=2.6)
    else:
        for k in (1, -1):
            c.segment((p[0] - 0.8 * s, p[1] - 0.8 * k * s), (p[0] + 0.8 * s, p[1] + 0.8 * k * s), color=BAD, width=2.6)


def mol(name):
    return molecules.structure(f"structures/{name}.yaml")


# ------------------------------------------------------------------------------------------ the four pairs of a problem
# Name in the tables, record in structures/ or the two atoms with their distance in angstroms, formula, electrons, dipole moment in D, turn, tilt and scale of the model.
PAIRS = ((("methane", "methane", "CH$_4$", 10, 0, 20, 15, 0.52), ("tetrachloromethane", "tetrachloromethane", "CCl$_4$", 74, 0, 20, 15, 0.52)),
         (("hexane", "hexane", "C$_6$H$_{14}$", 50, 0, 0, 8, 0.38), ("2,2-dimethylbutane", "2-2-dimethylbutane", "C$_6$H$_{14}$", 50, 0, 20, 10, 0.38)),
         (("propane", "propane", "C$_3$H$_8$", 26, 0.084, 0, 10, 0.5), ("chloromethane", "chloromethane", "CH$_3$Cl", 26, 1.87, 0, 10, 0.5)),
         (("hydrogen chloride", (("H", 1.275), "Cl"), "HCl", 18, 1.08, 0, 0, 0.7), ("chlorine", (("Cl", 1.988), "Cl"), "Cl$_2$", 34, 0, 0, 0, 0.7)))


def four_pairs(c, words):
    """The eight molecules of PAIRS in four frames, 13.46 cm by 9.1 cm. words(pair) gives the two lines under each molecule and
    one line for the foot of the frame, or None."""
    for k, two in enumerate(PAIRS):
        x0, y0 = 0.15 + 6.68 * (k % 2), 4.65 - 4.55 * (k // 2)
        c.rounded_rect(x0, y0, x0 + 6.48, y0 + 4.4, 0.12, color="muted", width=0.8)
        c.text((x0 + 0.4, y0 + 4.05), f"({'abcd'[k]})")
        lines, foot = words(two)
        for j, (_, file, formula, _, _, turn, tilt, scale) in enumerate(two):
            x, y = x0 + 1.75 + 3.0 * j, y0 + 2.95
            if isinstance(file, str):
                models.molecule(c, mol(file), turn=turn, tilt=tilt, scale=scale, at=(x, y))
            else:
                (one, long), other = file
                built(c, [(one, (-long / 2, 0, 0)), (other, (long / 2, 0, 0))], [(0, 1, 1)], scale=scale, at=(x, y))
            for i, line in enumerate((formula, *lines[j])):
                c.text((x, y0 + 1.55 - 0.42 * i), r"\strut " + line, size="" if i == 0 else "small")
        if foot:
            c.text((x0 + 3.24, y0 + 0.3), r"\strut " + foot, color=HOLD, size="small")
