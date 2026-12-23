"""Shared by the figures of P3, Chapter 3 "The Heat Tables": the tables of the gases, the readings of 1913, the steel vessel in
its bucket, levels, bars and a flame.

    H("N2", 723.15)                           # kJ/mol from 298.15 K
    steel(c, 4, 1, 1.0)                       # the vessel, cut open, with the middle of its lower side at (4, 1)

The canvas is in centimetres.
"""

import csv
import math

import numpy as np
from _p3 import GREY, HEAT, MATTER, STOCK, STRUT, WORK, page, tint

from chb.figlib import physics

R = 8.314462618
RT = R * 298.15 / 1000                       # kJ/mol at 25 degrees
STEEL, WATER, FIRE, COLD = "#B4BBC4", "#DCEAF7", "#E07B1A", "#1D4ED8"
OX, NIT, CAR, HYD = "#C2410C", "#1D4ED8", "#374151", "#6B7280"

# enthalpies of formation at 298.15 K, kJ/mol: CODATA (cox1989), benzoic acid from jessup1942, methane from wagman1968
F = {"CO2": -393.51, "CO": -110.53, "H2O(l)": -285.83, "H2O(g)": -241.826, "NH3": -45.94, "CH4": -74.81, "N2": 0.0, "H2": 0.0, "O2": 0.0}


def _gases():
    out = {}
    with open("data/P3/gas-heats/extract/gases.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["gas"], []).append(tuple(float(r[k]) for k in ("T_K", "Cp_J_per_K_mol", "H_minus_H298_kJ_per_mol", "log10_Kf")))
    return out


GASES = _gases()


def _piece(gas, T):
    rows = GASES[gas]
    if not rows[0][0] <= T <= rows[-1][0]:
        raise ValueError(f"the table of {gas} ends at {rows[-1][0]:g} K")
    for a, b in zip(rows, rows[1:]):
        if a[0] <= T <= b[0]:
            return a, b, (T - a[0]) / (b[0] - a[0])
    raise ValueError(gas)


def H(gas, T):
    """The heat that one mole takes up from 298.15 K to T, in kJ/mol: a smooth line through the table with its slopes."""
    a, b, x = _piece(gas, T)
    w = (b[0] - a[0]) / 1000
    return ((1 + 2 * x) * (1 - x) ** 2 * a[2] + x * (1 - x) ** 2 * w * a[1] + x * x * (3 - 2 * x) * b[2] + x * x * (x - 1) * w * b[1])


def CP(gas, T):
    """The heat capacity in J/(mol K), straight between the lines of the table."""
    a, b, x = _piece(gas, T)
    return a[1] + x * (b[1] - a[1])


def ammonia_heat(T):
    """The heat of N2 + 3 H2 -> 2 NH3 at T, from the tables of JANAF."""
    return 2 * -45.898 + 2 * H("NH3", T) - H("N2", T) - 3 * H("H2", T)


def readings(path):
    """The readings of a page of 1913: a list of (period, seconds of the clock, ohm)."""
    out = []
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            h, m, s = r["time"].split(":")
            out.append((r["period"], int(h) * 3600 + int(m) * 60 + int(s), float(r["ohm"])))
    return out


def line(points):
    """The straight line through points: slope and the value at zero."""
    n = len(points)
    x, y = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    s = sum((p[0] - x) * (p[1] - y) for p in points) / sum((p[0] - x) ** 2 for p in points)
    return s, y - s * x


# ------------------------------------------------------------------------------------------------ words
def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def grey(c, x, y, text, **kw):
    words(c, x, y, text, "mutedtext", **kw)


def signed(v, digits=1):
    """A number with a true minus sign, for a label in words."""
    return f"${v:.{digits}f}$"


# ------------------------------------------------------------------------------------------------ things
def _put(o, s, pts):
    return [(o[0] + s * x, o[1] + s * y) for x, y in pts]


def flame(c, x, y, s=1.0, colour=FIRE, inner="#FCD34D"):
    """A flame with its foot at (x, y), about s high."""
    t = np.linspace(0, 1, 40)
    for k, col in ((1.0, colour), (0.55, inner)):
        half = 0.32 * k * s * np.sin(math.pi * t ** 0.6) * (1 - 0.25 * t)
        left = [(x - h, y + k * s * u) for h, u in zip(half, t)]
        right = [(x + h, y + k * s * u) for h, u in zip(half, t)]
        c.path(left + right[::-1], closed=True, fill=col, color=None)


def steel(c, x, y, s=1.0, sample=True, burning=False, gas="#EEF4FA", wires=True):
    """The steel vessel, cut open: thick wall, lid with a valve, a dish with the sample. (x, y) is the middle of its lower side. It is
    1.7 s wide and 2.6 s high. Gives the places of its parts."""
    c.path(_put((x, y), s, [(-0.85, 0), (0.85, 0), (0.85, 2.0), (-0.85, 2.0)]), closed=True, fill=STEEL, color="ink", width=1.0)
    c.path(_put((x, y), s, [(-0.62, 0.24), (0.62, 0.24), (0.62, 1.95), (-0.62, 1.95)]), closed=True, fill=gas, color="ink", width=0.7)
    c.path(_put((x, y), s, [(-0.95, 1.9), (0.95, 1.9), (0.95, 2.22), (-0.95, 2.22)]), closed=True, fill=tint(STOCK, 0.45), color="ink", width=1.0)
    c.path(_put((x, y), s, [(0.38, 2.22), (0.62, 2.22), (0.62, 2.5), (0.38, 2.5)]), closed=True, fill=tint(STOCK, 0.6), color="ink", width=0.8)
    if wires:
        for d in (-0.3, 0.06):
            c.segment(*_put((x, y), s, [(d, 2.45), (d, 0.72)]), color=MATTER, width=1.4)
        c.path(_put((x, y), s, [(-0.3, 0.74), (-0.18, 0.62), (-0.06, 0.62), (0.06, 0.74)]), color=MATTER, width=0.9)
    c.path(_put((x, y), s, [(-0.34, 0.62), (-0.28, 0.45), (0.06, 0.45), (0.12, 0.62)]), color="ink", width=1.4)
    if sample:
        c.path(_put((x, y), s, [(-0.24, 0.47), (0.02, 0.47), (0.02, 0.6), (-0.24, 0.6)]), closed=True, fill="white", color="ink", width=0.7)
    if burning:
        flame(c, x - 0.11 * s, y + 0.56 * s, 0.75 * s)
    return {"lid": (x + 0.7 * s, y + 2.06 * s), "valve": (x + 0.5 * s, y + 2.42 * s), "wall": (x + 0.74 * s, y + 1.1 * s),
            "gas": (x + 0.36 * s, y + 1.3 * s), "sample": (x - 0.02 * s, y + 0.53 * s), "wire": (x + 0.06 * s, y + 1.5 * s)}


def thermo(c, x, y0, y1, level=0.6, colour=HEAT, r=0.13):
    """A thermometer that stands with its bulb at (x, y0)."""
    w = 0.45 * r
    c.path([(x - w, y0), (x - w, y1), (x + w, y1), (x + w, y0)], fill="white", color="ink", width=0.7)
    c.segment((x, y0), (x, y0 + level * (y1 - y0)), color=colour, width=2.0)
    c.circle((x, y0), r, n=30, fill=colour, color="ink", width=0.7)


def bucket(c, x, y, s=1.0, burning=False, level=0.55, jacket=False):
    """The steel vessel in its bucket of water, with a stirrer and a thermometer. (x, y) is the middle of the lower side of the bucket,
    which is 3.4 s wide and 3.3 s high."""
    if jacket:
        c.path(_put((x, y), s, [(-2.35, -0.45), (2.35, -0.45), (2.35, 3.6), (1.98, 3.6), (1.98, -0.12), (-1.98, -0.12), (-1.98, 3.6), (-2.35, 3.6)]),
               closed=True, fill=tint(MATTER, 0.8), color="ink", width=0.8)
    c.path(_put((x, y), s, [(-1.7, 0), (1.7, 0), (1.7, 3.0), (-1.7, 3.0)]), closed=True, fill=WATER, color=None)
    c.path(_put((x, y), s, [(-1.7, 3.3), (-1.7, 0), (1.7, 0), (1.7, 3.3)]), color="ink", width=1.3)
    c.segment(*_put((x, y), s, [(-1.7, 3.0), (1.7, 3.0)]), color="#7DA7CF", width=1.0)
    p = steel(c, x, y + 0.18 * s, s, burning=burning)
    for d in (-0.3, 0.06):
        c.segment((x + d * s, y + 2.6 * s), (x + d * s, y + 3.75 * s), color=MATTER, width=1.0)
    c.segment((x - 1.32 * s, y + 0.5 * s), (x - 1.32 * s, y + 3.8 * s), color="ink", width=1.6)
    for q in (0.5, 1.7):
        c.path(_put((x, y), s, [(-1.55, q - 0.08), (-1.09, q + 0.08)]), color="ink", width=2.2)
    thermo(c, x + 1.34 * s, y + 0.55 * s, y + 4.1 * s, level, r=0.12 * s ** 0.5)
    p.update(water=(x - 1.15 * s, y + 2.6 * s), stirrer=(x - 1.32 * s, y + 3.6 * s), thermometer=(x + 1.34 * s, y + 3.8 * s),
             side=(x + 1.7 * s, y + 1.5 * s))
    return p


def note(c, p, q, text, pos="right", colour="ink"):
    """A word at q with a thin line to the point p."""
    c.segment(q, p, color="muted", width=0.6)
    c.circle(p, 0.04, n=16, fill="ink", color=None)
    c.text(q, STRUT + text, pos=pos, color=colour, gap=1.5)


def level(c, x0, x1, y, text="", pos="above", colour="ink", at=0.5, dash="solid"):
    """A level of energy with its words."""
    c.segment((x0, y), (x1, y), color=colour, width=1.6, dash=dash)
    if text:
        c.text((x0 + at * (x1 - x0), y), text if text.startswith("$") else STRUT + text, pos=pos, color=colour, gap=1.5)


def step(c, x, y0, y1, text="", side="right", colour=HEAT, width=1.6, at=0.5):
    """An arrow between two levels with its words."""
    c.arrow((x, y0), (x, y1), color=colour, width=width)
    if text:
        c.text((x, y0 + at * (y1 - y0)), text if text.startswith("$") else STRUT + text, pos=side, color=colour, gap=3)


def rect(c, x0, y0, x1, y1, fill, colour="ink", width=0.7, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=fill, color=colour, width=width, dash=dash)


__all__ = ["CAR", "COLD", "CP", "F", "FIRE", "GASES", "GREY", "H", "HEAT", "HYD", "MATTER", "NIT", "OX", "R", "RT", "STEEL", "STOCK", "STRUT",
           "WATER", "WORK", "ammonia_heat", "bucket", "flame", "grey", "level", "line", "note", "page", "physics", "readings", "rect", "signed",
           "steel", "step", "thermo", "tint", "words"]
