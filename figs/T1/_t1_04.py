"""Shared by the figures of T1, Chapter 4: the colour of each gas, the atoms of the substances, flames, ticks and ledgers.

`same(ins, outs)` stops a program whose atoms do not close. Each figure with an account calls it. All sizes in centimetres.
"""

import math

from _t1 import BACK, FILL, GREY, MASS, SUGAR, WATER, tint, words
from _t1_numbers import MOLAR as TABLE

from chb.figlib import MAIN
from chb.figlib.particles import atoms_of

COAL, GREEN = "#374151", "#4D7C0F"
BAD = "#8F5B00"                               # what is lost
GAS = {"N2": MASS, "H2": SUGAR, "NH3": GREEN, "O2": SUGAR, "CO2": COAL, "H2O": WATER, "CH4": "#0F766E", "CO": "#6B3F1D"}
MOLAR = {**TABLE, "CO": 28.010, "C3H8": 44.097, "C3H6": 42.081, "C2H6": 30.070, "C2H4": 28.054, "CaCO3": 100.086, "CaO": 56.077, "C": 12.011}
TEX = {"N2": r"$\mathrm{N_2}$", "H2": r"$\mathrm{H_2}$", "NH3": r"$\mathrm{NH_3}$", "O2": r"$\mathrm{O_2}$", "CO2": r"$\mathrm{CO_2}$",
       "H2O": r"$\mathrm{H_2O}$", "CH4": r"$\mathrm{CH_4}$", "CO": r"$\mathrm{CO}$", "C3H8": r"$\mathrm{C_3H_8}$",
       "C3H6": r"$\mathrm{C_3H_6}$", "C2H6": r"$\mathrm{C_2H_6}$", "C2H4": r"$\mathrm{C_2H_4}$", "C": r"$\mathrm{C}$"}


def atoms(flows):
    """{substance: amount} -> {element: amount of its atoms}."""
    out = {}
    for sub, n in flows.items():
        for e, k in atoms_of(sub).items():
            out[e] = out.get(e, 0) + k * n
    return out


def mass(flows):
    """The mass in grams for amounts in moles."""
    return sum(MOLAR[s] * n for s, n in flows.items())


def same(ins, outs, tol=0.05):
    """Stops the program when the atoms of an element do not close. Gives the atoms."""
    a, b = atoms(ins), atoms(outs)
    for e in {*a, *b}:
        if abs(a.get(e, 0) - b.get(e, 0)) > tol:
            raise ValueError(f"{e} does not close: {a.get(e, 0):g} in, {b.get(e, 0):g} out")
    return a


def react(feed, *steps):
    """What leaves: the feed changed by each (extent, {substance: number in the equation, negative for what is used})."""
    out = dict(feed)
    for extent, nu in steps:
        for s, k in nu.items():
            out[s] = out.get(s, 0) + k * extent
    same(feed, out)
    return out


def tick(c, x, y, s=0.16, colour=GREEN):
    """A tick with its middle at (x, y)."""
    c.path([(x - s, y), (x - 0.3 * s, y - 0.75 * s), (x + 1.1 * s, y + 0.95 * s)], color=colour, width=1.8)


def cross(c, x0, y0, x1, y1):
    """The mark of a wrong idea: two grey strokes."""
    c.segment((x0, y0), (x1, y1), color=GREY, width=1.6)
    c.segment((x0, y1), (x1, y0), color=GREY, width=1.6)


def card(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    """A sheet of paper or a panel, with a title at its upper edge."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=1.0, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def block(c, x0, y0, x1, y1, colour=GREY, k=0.6, width=0.9, layer=FILL):
    """A box with corners."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=tint(colour, k), layer=layer)


def flame(c, x, y, h=1.6, w=0.9, yellow=False):
    """A flame of gas with its foot at (x, y): blue, or yellow when it gets too little air."""
    def drop(s, colour, k):
        pts = []
        for i in range(41):
            t = math.pi * i / 40
            pts.append((x + 0.5 * w * s * math.sin(t) * (1 - i / 40) ** 0.45 * 1.35, y + h * s * (1 - math.cos(t)) / 2))
        c.path(pts + [(2 * x - px, py) for px, py in reversed(pts)], closed=True, color=colour, width=0.9, fill=tint(colour, k), layer=MAIN)
    drop(1.0, "#D97706" if yellow else WATER, 0.72)
    drop(0.55, "#D97706" if yellow else "#0F766E", 0.4)


def beam(c, x, y, w, foot=1.0):
    """The beam of a balance that is level, with its middle at (x, y) and its foot under it."""
    c.segment((x - w / 2, y), (x + w / 2, y), width=2.0)
    c.path([(x, y), (x - 0.45, y - foot), (x + 0.45, y - foot)], closed=True, width=1.0, fill=tint(GREY, 0.6), layer=MAIN)


def split_square(c, x0, y0, side, x, s, names=True):
    """The feed as a square: the width is cut at the conversion x, and the strip on the left at the selectivity s."""
    xc, yc, x1, y1 = x0 + x * side, y0 + s * side, x0 + side, y0 + side
    block(c, xc, y0, x1, y1, GREY, 0.88)
    block(c, x0, yc, xc, y1, BAD, 0.6)
    block(c, x0, y0, xc, yc, GREEN, 0.55)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=1.4)
    if names:
        words(c, (x0 + xc) / 2, (y0 + yc) / 2, ["product", f"{x * s:.2f}"])
        words(c, (xc + x1) / 2, (y0 + y1) / 2, ["came through", "unchanged"])


__all__ = ["BAD", "split_square", "BACK", "COAL", "FILL", "GAS", "GREEN", "GREY", "MAIN", "MASS", "MOLAR", "SUGAR", "TEX", "WATER", "atoms", "beam", "block", "card",
           "cross", "flame", "mass", "react", "same", "tick", "tint", "words"]
