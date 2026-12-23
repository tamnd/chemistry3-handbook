"""Shared by the figures of I1, Chapter 6: the numbers of group 2, the cards, the balls of the ions and a plain frame for a graph.

Each number stands here once. The energies are those of the chapter, for 25 °C, from the tables of 1982 (wagman1982).
"""

import math

import numpy as np

from _i1_02 import DOWN, GOLD, MARK, PULL, PUSH, STRUT, UP, WRONG, page, step
from chb.figlib import FULL, tint
from chb.figlib import elements as el

__all__ = ["ANION", "CATION", "DOWN", "FULL", "GOLD", "HEAT", "HYD", "KSP", "MARK", "METALS", "NARROW", "OXY", "PULL", "PUSH", "STONE", "STRUT", "UP", "WATER", "WRONG",
           "arrow", "ball", "card", "carbonate", "cross", "cup", "el", "frame", "hooks", "math", "np", "page", "phosphate", "step", "sulfate", "tick", "tint",
           "water", "words"]

NARROW = 0.9 * FULL
METALS = ("Mg", "Ca", "Sr", "Ba")
CATION = {"Be": "#D98C2B", "Mg": "#7FB77E", "Ca": "#C084CF", "Sr": "#5B8FD6", "Ba": "#C2574B"}      # one colour for each metal in all pictures
ANION, OXY, HYD, WATER, STONE = "#F0DC9A", "#E58A80", "#FFFFFF", "#CFE3F5", "#EDE8DC"
RADIUS = {"Mg": 74, "Ca": 104, "Sr": 118, "Ba": 135}                                               # pm, Chapter 2
# Carbonate -> oxide + CO2: kJ/mol and J/(mol K)
HEAT = {"Mg": (100.6, 175.0), "Ca": (178.3, 160.6), "Sr": (234.6, 171.0), "Ba": (269.3, 172.1)}
assert [round(1000 * h / s) for h, s in HEAT.values()] == [575, 1110, 1372, 1565]
KSP = {"sulfate": (5.03, -4.15, -6.46, -9.97), "fluoride": (-10.1, -9.83, -8.36, -6.74)}             # logarithms to the base ten


def words(c, x, y, lines, pos="right", size="footnotesize", lead=0.42, color="ink", gap=0):
    """Several lines of words, the first one at (x, y)."""
    for i, line in enumerate(lines):
        c.text((x, y - i * lead), STRUT + line, pos=pos, size=size, color=color, gap=gap)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.13):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width)


def cross(c, x, y, s=0.16, color=WRONG):
    for k in (-1, 1):
        c.segment((x - s, y - k * s), (x + s, y + k * s), color=color, width=2.2)


def tick(c, x, y, s=0.17, color=MARK):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + 1.1 * s, y + s)], color=color, width=2.2)


def hooks(c, w, h, mid):
    """The two halves of a figure with a wrong idea: a cross on the left and a hook on the right, over the two fields."""
    card(c, 0.1, 0.1, mid - 0.12, h - 0.1, fill=tint(WRONG, 0.94), color=WRONG, width=0.9)
    card(c, mid + 0.12, 0.1, w - 0.1, h - 0.1, fill=tint(MARK, 0.94), color=MARK, width=0.9)
    cross(c, 0.45, h - 0.45)
    c.text((0.75, h - 0.45), STRUT + "wrong", pos="right", gap=0, color=WRONG, size="footnotesize")
    tick(c, mid + 0.48, h - 0.45)
    c.text((mid + 0.82, h - 0.45), STRUT + "right", pos="right", gap=0, color=MARK, size="footnotesize")


def arrow(c, p, q, color="ink", width=1.6):
    c.arrow(p, q, color=color, width=width)


def ball(c, x, y, r, name="", fill=ANION, size="footnotesize", pale=0.25, **kw):
    """A round ion with its name in upright letters: "Ca^{2+}". """
    c.circle((x, y), r, n=72, fill=tint(fill, pale) if fill != HYD else fill, color="ink", width=0.8)
    if name:
        c.label((x, y), rf"\mathrm{{{name}}}", pos="center", size=size, tick=True, **kw)


def group(c, x, y, k, mid, name, n, turn, colour):
    ends = [(x + 1.15 * k * math.cos(math.radians(turn + 360 * i / n)), y + 1.15 * k * math.sin(math.radians(turn + 360 * i / n))) for i in range(n)]
    for p in ends:
        c.segment((x, y), p, width=2.2)
    for p in ends:
        c.circle(p, 0.62 * k, n=40, fill=tint(OXY, 0.3), color="ink", width=0.7)
    c.circle((x, y), 0.62 * k, n=40, fill=colour, color="ink", width=0.7)
    if name:
        c.label((x, y), rf"\mathrm{{{name}}}", pos="center", size="scriptsize", tick=True)


def carbonate(c, x, y, k=0.36, turn=90, name=""):
    group(c, x, y, k, "C", name, 3, turn, "#8C9096")


def sulfate(c, x, y, k=0.36, turn=45, name=""):
    group(c, x, y, k, "S", name, 4, turn, "#F0D24A")


def phosphate(c, x, y, k=0.36, turn=45, name=""):
    group(c, x, y, k, "P", name, 4, turn, "#E8954A")


def water(c, x, y, k=0.3, turn=-90):
    """A flat water molecule. turn is the direction from the oxygen atom to the side of the hydrogen atoms."""
    for a in (-52, 52):
        t = math.radians(turn + a)
        c.circle((x + 1.05 * k * math.cos(t), y + 1.05 * k * math.sin(t)), 0.55 * k, n=30, fill=HYD, color="ink", width=0.7)
    c.circle((x, y), 0.85 * k, n=40, fill=tint(OXY, 0.3), color="ink", width=0.7)


def cup(c, x, y, w, h, level, fill=WATER, lean=0.0):
    """An open glass with a flat floor: lower left corner (x, y), and the liquid up to `level`."""
    d = lean * level / h
    if level:
        c.polygon([(x, y), (x + w, y), (x + w + d, y + level), (x - d, y + level)], fill=fill, color=None)
        c.segment((x - d, y + level), (x + w + d, y + level), width=0.8)
    c.path([(x - lean, y + h), (x, y), (x + w, y), (x + w + lean, y + h)], width=1.4)


def frame(c, x0, y0, x1, y1, xr, yr, xt, yt, xname="", yname="", xl=None, yl=None, grid=True):
    """A plain frame for a graph in the box (x0, y0, x1, y1), and the two functions from values to centimetres."""
    X = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])      # noqa: E731
    Y = lambda v: y0 + (y1 - y0) * (v - yr[0]) / (yr[1] - yr[0])      # noqa: E731
    for i, v in enumerate(xt):
        if grid:
            c.segment((X(v), y0), (X(v), y1), color="light", width=0.6)
        c.segment((X(v), y0), (X(v), y0 - 0.1), width=0.8)
        c.label((X(v), y0 - 0.12), xl[i] if xl else f"{v:g}", pos="below", gap=1.5, size="footnotesize", tick=True)
    for i, v in enumerate(yt):
        if grid:
            c.segment((x0, Y(v)), (x1, Y(v)), color="light", width=0.6)
        c.segment((x0, Y(v)), (x0 - 0.1, Y(v)), width=0.8)
        c.label((x0 - 0.12, Y(v)), yl[i] if yl else f"{v:g}", pos="left", gap=1.5, size="footnotesize", tick=True)
    c.path([(x0, y1), (x0, y0), (x1, y0)], width=1.0)
    if xname:
        c.text((x1, y0 - 0.85), STRUT + xname, pos="left", gap=0, size="footnotesize")
    if yname:
        c.text((x0 - 0.1, y1 + 0.3), STRUT + yname, pos="right", gap=0, size="footnotesize")
    return X, Y
