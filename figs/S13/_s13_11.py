"""Shared by the figures of S13, Chapter 11: the members of three families, two prices, and small drawings.

Melting points, boiling points, densities and prices come from the cards of the volume (data/S13/element-cards). TAKE has what comes back when an atom takes
one electron, in eV, as the pages of PubChem and NIST give it.
"""

import math
from pathlib import Path

from _s13 import NEUTRON, PROTON
from _s13_cards import card

from chb.figlib import tint

ROOT = Path(__file__).resolve().parents[2]
TAKE = {"F": 3.40, "Cl": 3.61, "Br": 3.36, "I": 3.06, "Na": 0.55}
ALKALI, HALOGEN, NOBLE = ("Li", "Na", "K", "Rb", "Cs"), ("F", "Cl", "Br", "I"), ("He", "Ne", "Ar", "Kr", "Xe", "Rn")
SOFT, SALT, GAS = "#0D9488", "#B45309", "#1D4ED8"          # the three families: metals, halogens, noble gases
_BALL = {"H": "#FFFFFF", "O": "#FCA5A5", "N": "#BFDBFE", "Na": "#DDD6FE", "K": "#C4B5FD", "Li": "#EDE9FE", "F": "#ECFCCB", "Cl": "#BBF7D0",
         "Br": "#FDBA74", "I": "#D8B4FE", "Ar": "#A5F3FC", "He": "#E0F2FE", "Ne": "#FECACA", "Cs": "#A78BFA"}


assert [f"{card(s).melting:.1f}" for s in ALKALI] == ["180.5", "97.8", "63.7", "39.3", "28.5"]
assert [f"{card(s).boiling:.0f}" for s in HALOGEN] == ["-188", "-34", "59", "185"]
assert [f"{card(s).price:.2f}" for s in ALKALI] == ["5.39", "5.14", "4.34", "4.18", "3.89"]


def ball(c, x, y, symbol, r=0.32, charge="", size="footnotesize"):
    """An atom or an ion as a ball with its symbol, so that the colour is never the only sign."""
    c.circle((x, y), r, fill=_BALL[symbol], color="ink", width=0.7)
    c.label((x, y), rf"\mathrm{{{symbol}{'^' + charge if charge else ''}}}", pos="center", size=size, tick=True)


def pair(c, x, y, symbol, r=0.32, turn=0.0, size="footnotesize"):
    """Two atoms that hold together, with the middle at (x, y)."""
    a = math.radians(turn)
    d = 0.88 * r
    for s in (-1, 1):
        ball(c, x + s * d * math.cos(a), y + s * d * math.sin(a), symbol, r, size=size)


def core(c, x, y, z, r=0.34):
    """A nucleus as one ball with the count of its protons, for pictures where no neutron matters."""
    c.circle((x, y), r, fill=PROTON, color=PROTON, width=0.5)
    c.label((x, y), f"{z}+", pos="center", color="white", size="footnotesize", tick=True)


def cup(c, x, y, w=1.3, h=1.6, level=0.7, colour="#E0F2FE", words=""):
    """An open glass with a liquid. (x, y) is the middle of its floor, and level is the filled share of the height."""
    if level:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], closed=True, fill=colour, color=None)
        c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color="muted", width=0.7)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.1)
    if words:
        c.text((x, y), words, pos="below", gap=3, size="footnotesize")


WATER = {"Cl": "#ECFCCB", "Br": "#FDBA74", "I": "#B45309", None: "#EFF6FF"}      # a halogen in water; None is a colourless solution
NAMES = {"F": "fluorine", "Cl": "chlorine", "Br": "bromine", "I": "iodine"}


def free_after(halogen, salt):
    """The halogen that is free in the glass at the end: the higher one of the column pushes the lower one out."""
    return max(halogen, salt, key=HALOGEN.index)


assert [free_after(a, b) for a in ("Cl", "Br", "I") for b in ("Cl", "Br", "I")] == ["Cl", "Br", "I", "Br", "Br", "I", "I", "I", "I"]


def cross(c, x, y, s=0.3, width=2.4):
    for d in (-1, 1):
        c.segment((x - s, y - d * s), (x + s, y + d * s), color=PROTON, width=width)


def hook(c, x, y, s=0.3, width=2.4):
    """The sign for right, as a pen makes it."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.75 * s), (x + s, y + 0.85 * s)], color="#0F6868", width=width)


def table_box(c, x0, y0, x1, y1, colour="ink", fill="white", r=0.12, width=0.9):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=fill)


__all__ = ["ALKALI", "GAS", "HALOGEN", "NAMES", "NEUTRON", "NOBLE", "ROOT", "SALT", "SOFT", "TAKE", "WATER", "ball", "card", "core", "cross",
           "cup", "free_after", "hook", "pair", "table_box", "tint"]
