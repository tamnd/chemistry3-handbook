"""Shared by the figures of P3, Chapter 6: the numbers of the chapter with their checks, and a few things to draw.

Red is heat, blue is work, purple is entropy and green is the Gibbs energy or the Helmholtz energy. Each of them has a
letter or a word too.
"""

import csv
import math
import re

from _p3 import ENTROPY, GIBBS, GREY, HEAT, MATTER, STOCK, STRUT, WORK, page, tint
from _p3_04 import BIG, COLD, SAND, WATER, ZERO, area, cross, cup, cylinder, flow, lines, say, signed, thermometer, tick
from _p3_border import blocked, border, crossing
from _p3_ideas import box, link

from chb.figlib import BACK
from chb.figlib import physics as ph

R, T25 = 8.314462618, 298.15
FREE = GIBBS

# --------------------------------------------------------------------------- changes at 25 °C: enthalpy kJ, entropy J/K
BAG, RUST = (25.69, 108.7), (-412.1, -137.4)
CHANGES = {"cold bag": BAG, "warm bag": RUST, "ice melts": (6.007, 21.99), "water evaporates": (44.004, 118.885)}


def gibbs(h, s, t=T25):
    """The change of the Gibbs energy in kJ, from kJ and J/K."""
    return h - t * s / 1000


def room(h, t=T25):
    """The change of the entropy of the room in J/K."""
    return -1000 * h / t


assert [round(gibbs(*x), 2) for x in (BAG, RUST)] == [-6.72, -371.13]
assert [round(room(x[0]), 1) for x in (BAG, RUST)] == [-86.2, 1382.2]

# ------------------------------------------------------------------------------------ one mole of argon in a rigid flask
CV = 1.5 * R


def argon(t):
    """The energy J, the entropy from 100 K on in J/K, and the foot of the tangent in J."""
    u, s = CV * t, CV * math.log(t / 100)
    return u, s, u - t * s


assert [round(x, d) for x, d in zip(argon(300), (0, 2, 0), strict=True)] == [3742, 13.70, -369]


def argon_u(s):
    """The energy of the argon for its entropy."""
    return CV * 100 * math.exp(s / CV)


# --------------------------------------------------------------------------- one mole of water in three forms, 1 bar
BOIL = 372.76
ICE = lambda t: 63.3 - 22.0 + 37.1 * math.log(t / ZERO)               # entropies in J/K
LIQUID = lambda t: 63.3 + 75.3 * math.log(t / ZERO)
STEAM = lambda t: LIQUID(BOIL) + 40660 / BOIL + 36 * math.log(t / BOIL)


def _climb(s, cp, t0, t):
    """The change of G in kJ from t0 to t for an entropy s at t0 and a constant heat capacity."""
    return -(s * (t - t0) + cp * (t * math.log(t / t0) - (t - t0))) / 1000


G_ICE = lambda t: _climb(ICE(ZERO), 37.1, ZERO, t)
G_LIQUID = lambda t: _climb(LIQUID(ZERO), 75.3, ZERO, t)
G_STEAM = lambda t: G_LIQUID(BOIL) + _climb(STEAM(BOIL), 36, BOIL, t)
assert [round(x) for x in (ICE(ZERO), LIQUID(ZERO), LIQUID(373.15), STEAM(373.15))] == [41, 63, 87, 196]
assert abs(G_STEAM(BOIL) - G_LIQUID(BOIL)) < 1e-12 and round(1000 * (G_LIQUID(272.15) - G_ICE(272.15))) == 22


def table(path):
    """The columns of a data table of P3."""
    with open(f"data/P3/{path}") as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    return {k: [float(r[k]) for r in rows] for k in rows[0]}


def ce(s):
    """A chemical formula or an equation as math: digits after a letter or a bracket go down."""
    s = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", s).replace("->", r"}\to\mathrm{").replace(" + ", r"\,+\,")
    return r"$\mathrm{" + re.sub(r"(?<=\d) (?=[A-Z])", r"\\,", s) + "}$"


def dot(c, p, colour="ink", r=0.09, open_=False):
    """A measured point, or an open ring."""
    c.circle(p, r, color=colour, fill="white" if open_ else colour, width=1.2 if open_ else 0.4)


def ion(c, x, y, sign, colour, r=0.24):
    """An ion with its charge."""
    c.circle((x, y), r, color=colour, fill=tint(colour, 0.55), width=0.8)
    c.text((x, y), "$" + sign + "$", size="footnotesize")


def bag(c, x, y, w, h, colour, name=""):
    """A shut bag from the front with welded edges, its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=STOCK, width=1.3, fill=tint(colour, 0.75))
    for s in (-1, 1):
        c.segment((x - w / 2 + 0.05, y + s * (h / 2 - 0.22)), (x + w / 2 - 0.05, y + s * (h / 2 - 0.22)), color=STOCK, width=0.6, dash="dashed")
    if name:
        say(c, x, y, name)


__all__ = ["BACK", "BAG", "BIG", "BOIL", "CHANGES", "COLD", "CV", "ENTROPY", "FREE", "GREY", "G_ICE", "G_LIQUID", "G_STEAM", "HEAT", "ICE", "LIQUID", "MATTER", "R", "RUST",
           "SAND", "STEAM", "STOCK", "STRUT", "T25", "WATER", "WORK", "ZERO", "area", "argon", "argon_u", "bag", "blocked", "border", "box", "ce", "cross", "crossing", "cup",
           "cylinder", "dot", "flow", "gibbs", "ion", "lines", "link", "page", "ph", "room", "say", "signed", "table", "thermometer", "tick", "tint"]
