"""Shared by the figures of E3, Chapter 5: molecules with letters for their rests and with electron arrows, the model of the brown, and the
model of a wet surface. All numbers of the models are chosen for the chapter, and the text says so."""

import copy
import math

import numpy as np
from _e3 import (
    COMPUTED,
    GREY,
    INK,
    MEASURED,
    PROTEIN,
    STRUT,
    SUGAR,
    WATER,
    coil,
    drop,
    hexagon,
    page,
    tint,
    words,
)
from _e3_07 import bent, cross, hook
from _e3_plot import FINE, Plot, bowl, card, jar, lines, way
from chb import mechanism as mech
from chb import molecule as mole
from chb.figlib import BACK, FULL, figure, molecules
from chb.figlib.tikz import FILL, MARK, Canvas

W = 2.54 * FULL                                           # the width of the page in centimetres
GAS = 8.314
WRONG, RIGHT, ACID, SMELL = "#B91C1C", "#15803D", "#7C3AED", "#15803D"
NITRO = "#1D4ED8"
H = math.sqrt(3) / 2
# The grey scale of the paper lab, from 0 to 6, and the browns of a crust with the same steps.
GREYS = ("#FFFFFF", "#E3E3E3", "#C4C4C4", "#A3A3A3", "#7F7F7F", "#5A5A5A", "#343434")
CRUST = ("#FBF6EA", "#F3E2BE", "#E4BF82", "#CB9350", "#A5682E", "#7A4519", "#4E2A10")


# ----------------------------------------------------------------------------------------------------- the models
def rate(energy, celsius, at150):
    """A rate constant from the activation energy in kJ/mol and its value at 150 degrees Celsius."""
    return at150 * np.exp(-energy * 1000 / GAS * (1 / (np.asarray(celsius, float) + 273.15) - 1 / 423.15))


def brown(tau):
    """The brown after the time tau = k t: a white stage first and then a steady pace."""
    tau = np.asarray(tau, float)
    return tau - 1 + np.exp(-tau)


def surface(pan, water, minutes, h=200.0, steps=6000):
    """Times in minutes and temperatures of a surface of 100 square centimetres with water in grams on it, on a pan with this temperature."""
    t = np.linspace(0, minutes, steps + 1)
    dt = 60 * (t[1] - t[0])
    temp, left, out = 20.0, float(water), []
    for _ in t:
        out.append(temp)
        if temp < 100 or left <= 0:
            temp += dt * (pan - temp) / 60
            if left > 0:
                temp = min(temp, 100.0)
        else:
            left -= h * 0.01 * (pan - 100) / 2257 * dt
    return t, np.array(out)


def browning(pan, water, minutes, energy=110.0, at150=1 / 3):
    """Times and brown of such a surface. The brown waits until the water is gone."""
    t, temp = surface(pan, water, minutes)
    k = np.where(temp > 100.01, rate(energy, temp, at150), 0.0)
    return t, brown(np.concatenate([[0], np.cumsum(k[:-1] * np.diff(t))]))


def shade(value, scale=CRUST):
    """The colour of a brown between the steps of a scale."""
    value = min(max(float(value), 0.0), len(scale) - 1.0)
    k = min(int(value), len(scale) - 2)
    a, b = (np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)]) for s in (scale[k], scale[k + 1]))
    return "#" + "".join(f"{round(v):02X}" for v in a + (value - k) * (b - a))


# --------------------------------------------------------------------------------------------------- the molecules
def _general(c, mol, xy, at, names, colours, pairs, arrows, bond, letters, h):
    mol = copy.deepcopy(mole.read(mol) if isinstance(mol, str) else mol)
    mol.xy = [xy[a.map] for a in mol.atoms]
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    c.fixed = 1.0
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    dotted = {index[n] for n in pairs}
    toward = {}
    for s, e in arrows:
        if len(s) == 1:
            i, goal = index[s[0]], index[next(n for n in e if n != s[0])]
            v = np.subtract(mol.xy[goal], mol.xy[i])
            if mol._bond(i, goal):
                used = [molecules._angle(np.subtract(mol.xy[j], mol.xy[i])) for j in mol._near(i)]
                v = molecules._turn(max((molecules._angle(v) + 75, molecules._angle(v) - 75),
                                        key=lambda t: (min(molecules._apart(t, u) for u in used), t)))
            toward[i] = molecules._angle(v)
    for i, a in enumerate(mol.atoms):
        n = a.map
        if n in names:                                    # R, or an open end ("")
            if names[n]:
                t, w = molecules._symbol(names[n].rstrip("'"))
                d.boxes[i] = [molecules._write(c, d.at[i], t, w, colours.get(n, "ink"))]
                if names[n].endswith("'"):
                    words(c, d.at[i][0] + w / 2 + 0.05, d.at[i][1] + 0.08, r"$'$", pos="center")
        elif a.symbol != "C" or n in letters or a.charge:
            side = h.get(n) or molecules._side(mol, i, i in dotted)
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, side, colours.get(n))
    molecules._bonds(c, d, bond, set(), "lines")
    molecules._electrons(c, d, dotted, toward, None)
    drawn = []
    for s, e in arrows:
        molecules.push(c, d, mech.Arrow(tuple(s), tuple(e)), index, color="accent", others=drawn)
    return d, index


def draw(c, smiles, xy, x, y, names=None, colours=None, pairs=(), arrows=(), bond=0.72, letters=(), h=None, middle=True):
    """A drawing from a SMILES with a number at each atom and their places xy in bonds. Its middle is at (x, y), or its left side at x.
    names are letters in the place of an atom ({3: "R"}), arrows are pairs such as ((5,), (5, 1)). Gives the function at(n)."""
    say = (names or {}, colours or {}, pairs, arrows, bond, letters, h or {})
    b = _general(Canvas(), smiles, xy, (0, 0), *say)[0].box
    d, index = _general(c, smiles, xy, (x - ((b[0] + b[2]) / 2 if middle else b[0]), y - (b[1] + b[3]) / 2), *say)
    return lambda n: d.at[index[n]]


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def sk(c, name, x, y, bond=0.5, **kw):
    """The skeletal formula of a record with its middle at (x, y). Gives the function at(n) with n from 0 in the order of the SMILES."""
    m = record(name)
    b = molecules.skeletal(Canvas(), m, (0, 0), bond=bond, **kw).box
    d = molecules.skeletal(c, m, (x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), bond=bond, **kw)
    return lambda n: d.at[n]


def spot(c, p, color=WRONG, r=0.17, k=0.55):
    """A coloured field behind an atom."""
    c.circle(tuple(p), r, fill=tint(color, k), color=None, layer=BACK)


def ring(c, p, color=WRONG, r=0.17, width=1.4):
    """A ring round an atom."""
    c.circle(tuple(p), r, fill=None, color=color, width=width, layer=MARK)


def smell(c, x, y, h=0.8, color=GREY, n=3, gap=0.3):
    """Waves over something that smells."""
    for k in range(n):
        s = (k - (n - 1) / 2) * gap
        c.path([(x + s + 0.07 * math.sin(2 * math.pi * t / 10), y + h * t / 16) for t in range(17)], color=color, width=1.1)


def heap(c, x, y, w=1.8, h=0.7, fill="white", grains=False):
    """A heap of a powder that stands with its middle on (x, y)."""
    top = [(x - w / 2 + w * t / 30, y + h * math.exp(-((t - 15) / 7.0) ** 2) - h * math.exp(-(15 / 7.0) ** 2)) for t in range(31)]
    c.polygon(top, fill=fill, color=INK, width=0.9)


def slice_(c, x, y, w=1.5, h=0.8, fill="#F3E2BE", inside="#FBF6EA"):
    """A slice of bread from the side with a crust all round it."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.14, fill=fill, color=INK, width=0.8, layer=FILL)
    if inside:
        c.rounded_rect(x - w / 2 + 0.13, y + 0.13, x + w / 2 - 0.13, y + h - 0.13, 0.1, fill=inside, color=None, layer=MARK)


__all__ = [
    "ACID",
    "BACK",
    "COMPUTED",
    "CRUST",
    "FILL",
    "FINE",
    "FULL",
    "GREY",
    "GREYS",
    "INK",
    "MARK",
    "MEASURED",
    "NITRO",
    "PROTEIN",
    "RIGHT",
    "SMELL",
    "STRUT",
    "SUGAR",
    "WATER",
    "WRONG",
    "H",
    "Plot",
    "W",
    "bent",
    "bowl",
    "brown",
    "browning",
    "card",
    "coil",
    "cross",
    "draw",
    "drop",
    "figure",
    "heap",
    "hexagon",
    "hook",
    "jar",
    "lines",
    "math",
    "np",
    "page",
    "rate",
    "record",
    "ring",
    "shade",
    "sk",
    "slice_",
    "smell",
    "spot",
    "surface",
    "tint",
    "way",
    "words",
]
