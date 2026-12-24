"""Shared by the figures of P6, Chapter 3: the sum of a list of states with what follows from it, and the things that come back
on its pages: a graph with its words, a door that is open in part, a pile of factors, a flow chart of boxes.

The sample of the text has two states with the gap of 1 kJ/mol. Each number that the text gives and a figure shows is computed
here or in the figure, and an `assert` compares the two.
"""

from math import exp, log

from _p6_02 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, SMALL, STORE, WAY, arrow, bars, box, hatch, levels,
                    many_bar, math, measured, named, page, pl, random, rect, rounded, tint, words)
from _p6_numbers import R, equal_steps, two_states

GAP = 1000.0                                               # J/mol, the gap of the text


# ---------------------------------------------------------------------------------------------- the numbers
def factors(energies, kt):
    """The Boltzmann factors of single states."""
    return [exp(-e / kt) for e in energies]


def shares_of(energies, kt):
    """The shares of single states."""
    w = factors(energies, kt)
    return [v / sum(w) for v in w]


def mole(t, gap=GAP):
    """The sum, the upper share, the energy, the heat capacity and the entropy of a mole with two states, in J, mol and K."""
    x = gap / (R * t)
    q, up, heat = two_states(x)
    return q, up, up * gap, heat * R, up * gap / t + R * log(q)


TABLE = {50: (1.0902, 0.083, 82.8, 2.37), 100: (1.3004, 0.231, 231.0, 4.49), 200: (1.5481, 0.354, 354.0, 5.40),
         300: (1.6697, 0.401, 401.1, 5.60), 1000: (1.8867, 0.470, 470.0, 5.75)}
for _t, (_q, _up, _u, _s) in TABLE.items():
    _m = mole(_t)
    assert abs(_m[0] - _q) < 6e-5 and abs(_m[1] - _up) < 6e-4 and abs(_m[2] - _u) < 0.06 and abs(_m[4] - _s) < 0.0051, _t


# ---------------------------------------------------------------------------------------------- drawing
def graph(c, where, xr, yr, xt, yt, xname, yname, over=0.18, low=0.75, high=0.45, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def door(c, x, y, share, w=0.8, h=1.5, color=FACTOR):
    """A doorway of the width w. The open part is coloured and has upright lines, and the closed part is grey."""
    rect(c, x, y, x + w, y + h, color="ink", fill=GREY, k=0.75, width=0.9)
    if share > 0:
        rect(c, x, y, x + w * share, y + h, color=color, fill=color, k=0.6, width=0.9)
        n = int(w * share / 0.13)
        for i in range(1, n + 1):
            c.segment((x + i * 0.13, y + 0.05), (x + i * 0.13, y + h - 0.05), color=color, width=0.5)


def pile_of(c, x, y, values, scale, w=0.6, k=0.6, light=True):
    """Bars on top of each other. Gives back the height of each joint, with the foot first."""
    out = [y]
    for i, v in enumerate(values):
        top = out[-1] + v * scale
        rect(c, x, out[-1], x + w, top, color=FACTOR, fill=FACTOR, k=k + 0.24 * (i % 2) if light else k, width=0.7, layer=FILL)
        out.append(top)
    return out


def card(c, x0, y0, x1, y1, rows, color="ink", k=0.88, size=None, width=0.9):
    """A box with one or more lines of words in its middle."""
    rect(c, x0, y0, x1, y1, color=color, fill=color, k=k, width=width)
    rows = [rows] if isinstance(rows, str) else rows
    for i, s in enumerate(rows):
        y = (y0 + y1) / 2 + 0.24 * (len(rows) - 1) - 0.48 * i
        words(c, (x0 + x1) / 2, y, s, **({"size": size} if size else {}))


__all__ = ["BACK", "ENERGY", "FACTOR", "FILL", "FULL", "GAP", "GREY", "MANY", "MARK", "MEASURED", "R", "SMALL", "STORE", "TABLE",
           "WAY", "arrow", "bars", "box", "card", "door", "equal_steps", "exp", "factors", "graph", "hatch", "levels", "log",
           "many_bar", "math", "measured", "mole", "named", "page", "pile_of", "pl", "random", "rect", "rounded", "shares_of",
           "tint", "two_states", "words"]
