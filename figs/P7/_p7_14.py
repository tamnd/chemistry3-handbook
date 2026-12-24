"""Shared by the figures of P7, Chapter 14: the cycle through empty space in kJ/mol and volts, the levels of couples and solids in eV below an
electron at rest outside, and a table of words."""

import math

from _p7 import GREY, STRUT, WATER, tint
from _p7_05 import graph, say
from _p7_06 import F, T, table
from _p7_numbers import R

from chb.figlib import MARK

EV = F / 1000                                              # kJ/mol for 1 eV and one particle
ABS = 4.44                                                 # V, the standard hydrogen electrode [jinnouchi2025, the measured value]
SPLIT = 48.581 * 4.184                                     # kJ/mol, H(g) of the tables NBS 270
ION = 13.59843449 * EV + R * T * math.log(2) / 1000        # the ionization energy and the two ways of the spin
CLUSTER, SKIN = -1104.5, -11.28 * EV                       # the proton into water: without the skin [stroh2026], with it [jinnouchi2025]
HIGH = SPLIT + ION
LEFT = {"cluster": HIGH + CLUSTER, "skin": HIGH + SKIN}    # kJ/mol
assert [round(v, 1) for v in (SPLIT, ION, HIGH, SKIN, *LEFT.values())] == [203.3, 1313.8, 1517.0, -1088.4, 412.5, 428.7]
assert [round(v / EV, 2) for v in LEFT.values()] == [4.28, 4.44] and round((SKIN - CLUSTER) / EV, 2) == 0.17

COUPLES = {"Na": table("Na+(aq)", "dfG") / EV, "Zn": table("Zn^2+(aq)", "dfG") / 2 / EV, "H": 0.0, "Cu": table("Cu^2+(aq)", "dfG") / 2 / EV,
           "Ag": table("Ag+(aq)", "dfG") / EV, "O2": -table("H2O(l)", "dfG") / 2 / EV, "F2": -table("F-(aq)", "dfG") / EV}
assert [round(v, 2) for v in COUPLES.values()] == [-2.71, -0.76, 0, 0.34, 0.80, 1.23, 2.89]


def level(volts):
    """The energy in eV, counted from an electron at rest outside, for a potential against hydrogen."""
    return -(volts + ABS)


assert [round(level(v), 2) for v in COUPLES.values()] == [-1.73, -3.68, -4.44, -4.78, -5.24, -5.67, -7.33]


def rung(c, x0, x1, y, **kw):
    """A level."""
    kw.setdefault("width", 1.6)
    c.segment((x0, y), (x1, y), layer=MARK, **kw)


def solid(c, x0, x1, low, high, empty, full, name="", colour=GREY):
    """A solid with a gap: full levels from low to full, empty ones from empty to high (all in centimetres of the page)."""
    c.path([(x0, low), (x1, low), (x1, full), (x0, full)], closed=True, color=None, fill=tint(colour, 0.45))
    c.path([(x0, empty), (x1, empty), (x1, high), (x0, high)], closed=True, color=None, fill=tint(colour, 0.9))
    c.segment((x0, full), (x1, full), width=1.4)
    c.segment((x0, empty), (x1, empty), width=1.4)
    if name:
        c.text(((x0 + x1) / 2, high), STRUT + name, pos="above", gap=2)


def words(c, xs, head, lines, top, step, width, pad=0.32, two=0.4):
    """A table of words. xs are the left edges of the columns; a cell is a string or a pair of lines. top is the middle of the head."""
    for x, h in zip(xs, head, strict=True):
        c.text((x, top), STRUT + (r"\textbf{" + h + "}" if h else ""), pos="right", gap=0)
    c.segment((xs[0] - 0.1, top - pad), (width, top - pad), width=0.9)
    y = top - pad - step / 2
    for n, line in enumerate(lines):
        for x, cell in zip(xs, line, strict=True):
            parts = [cell] if isinstance(cell, str) else list(cell)
            for k, t in enumerate(parts):
                if t:
                    c.text((x, y + two * ((len(parts) - 1) / 2 - k)), STRUT + t, pos="right", gap=0)
        c.segment((xs[0] - 0.1, y - step / 2), (width, y - step / 2), width=0.9 if n == len(lines) - 1 else 0.4, color="ink" if n == len(lines) - 1 else GREY)
        y -= step


__all__ = ["ABS", "CLUSTER", "COUPLES", "EV", "F", "GREY", "HIGH", "ION", "LEFT", "R", "SKIN", "SPLIT", "STRUT", "T", "WATER", "graph", "level", "rung", "say",
           "solid", "tint", "words"]
