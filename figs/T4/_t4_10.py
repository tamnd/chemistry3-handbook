"""Shared by the figures of T4, Chapter 10 "From Alkenes to Everything": formulas, small molecules with letters, beads, graphs, and the
numbers of the text. Prices, yields and costs are invented unless the page says something else.

No figure of this chapter gives a temperature, a pressure or a recipe of a catalyst (docs/plan/volumes/T4.md, section 7).
"""

import math
import re

from _t4 import *
from _t4 import __all__ as _all
from _t4_numbers import molar

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GOOD, OXY, CHLOR, METAL, NEW = "#0F6868", "#B91C1C", "#4D7C0F", "#2F6FB0", "#6D28D9"      # ethene, oxygen, chlorine, a metal, the new atom
COPPER, WATER, ASH = "#A1541A", "#2F6FB0", "#3F3F46"
E, EO, VC = molar("C2H4"), molar("C2H4O"), molar("C2H3Cl")
CL2, HCL, O2, CO2, H2O = molar("Cl2"), molar("HCl"), molar("O2"), molar("CO2"), molar("H2O")
LIME, SALT = 74.092, 110.98                                                              # Ca(OH)2 and CaCl2


# ---------------------------------------------------------------------------------------------- the numbers of the text
def ethene_per_tonne(s):
    return E / EO / s


def ash_per_tonne(s):
    return 2 * CO2 / EO * (1 / s - 1)


def oxygen_per_tonne(s):
    return (O2 / 2 + 3 * O2 * (1 / s - 1)) / EO


OLD_IN = {"ethene": E / EO, "chlorine": CL2 / EO, "lime": LIME / EO}
OLD_OUT = {"oxide": 1.0, "salt": SALT / EO, "water": H2O / EO}
PLANT = {"ethene": E / VC, "chlorine": CL2 / 2 / VC, "returned": HCL / VC, "oxygen": O2 / 4 / VC, "water": H2O / 2 / VC}
DOWN = {"ring": -105.1, "ash": -1323.2}                                                  # kJ/mol, linstrom2026
SHARE = {"LDPE": (0.920, 49), "LLDPE": (0.918, 47), "between": (0.935, 59), "HDPE": (0.955, 72)}

assert [round(ethene_per_tonne(s), 3) for s in (1, 0.8, 0.9)] == [0.637, 0.796, 0.708]
assert [round(ash_per_tonne(s), 2) for s in (0.8, 0.9)] == [0.50, 0.22]
assert [round(v, 2) for v in OLD_IN.values()] == [0.64, 1.61, 1.68] and [round(v, 2) for v in OLD_OUT.values()] == [1.0, 2.52, 0.41]
assert abs(sum(OLD_IN.values()) - sum(OLD_OUT.values())) < 0.002
assert [round(v, 3) for v in PLANT.values()] == [0.449, 0.567, 0.583, 0.128, 0.144]
assert all(round(100 * (1 / 0.855 - 1 / d) / (1 / 0.855 - 1 / 1.0)) == s for d, s in SHARE.values())


# ---------------------------------------------------------------------------------------------- formulas and molecules
def f(formula):
    """The formula as math: f("C2H4") gives C with a small 2 and H with a small 4; a charge follows ^."""
    body, _, charge = formula.partition("^")
    body = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", body)
    return r"$\mathrm{" + body + (f"^{{{charge}}}" if charge else "") + "}$"


def molecule(c, x, y, at, bonds, s=0.75, ink=None, gap=0.2, width=1.2):
    """Letters and lines. at is {name: (letter, dx, dy)} in bond lengths; an empty letter is a corner. bonds are (a, b, order).
    ink colours an atom, and a bond between two coloured atoms of one colour. Gives the places of the atoms."""
    ink = ink or {}
    place = {k: (x + s * dx, y + s * dy) for k, (_, dx, dy) in at.items()}
    for a, b, n in bonds:
        (x0, y0), (x1, y1) = place[a], place[b]
        d = math.hypot(x1 - x0, y1 - y0)
        u, v = (x1 - x0) / d, (y1 - y0) / d
        g0, g1 = (gap if at[a][0] else 0), (gap if at[b][0] else 0)
        colour = ink.get(a, "ink") if ink.get(a, "ink") == ink.get(b, "ink") else "ink"
        for t in {1: (0,), 2: (-0.045, 0.045), 3: (-0.08, 0, 0.08)}[n]:
            c.segment((x0 + g0 * u - t * v, y0 + g0 * v + t * u), (x1 - g1 * u - t * v, y1 - g1 * v + t * u), color=colour, width=width)
    for k, (letter, _, _) in at.items():
        if letter:
            c.text(place[k], f(letter), pos="center", color=ink.get(k, "ink"), gap=0)
    return place


ETHENE = ({"1": ("C", -0.5, 0), "2": ("C", 0.5, 0), "a": ("H", -1.0, 0.8), "b": ("H", -1.0, -0.8), "c": ("H", 1.0, 0.8), "d": ("H", 1.0, -0.8)},
          [("1", "2", 2), ("1", "a", 1), ("1", "b", 1), ("2", "c", 1), ("2", "d", 1)])
RING = ({"1": ("H2C", -0.62, 0), "2": ("CH2", 0.62, 0), "o": ("O", 0, 0.95)}, [("1", "2", 1), ("1", "o", 1), ("2", "o", 1)])


# ---------------------------------------------------------------------------------------------- beads, bands, curves
def bead(c, x, y, r, colour, k=0.35):
    c.circle((x, y), r, n=36, fill=tint(colour, k), color=colour, width=0.8, layer=MARK)


def small(c, x, y, what, r=0.13, turn=0.0):
    """A molecule as beads without a scale: ethene a green pair with two lines, the ring with a red bead on it, oxygen a red pair, carbon
    monoxide, hydrogen, water, carbon dioxide."""
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    at = lambda a, b: (x + r * (a * u - b * v), y + r * (a * v + b * u))                     # noqa: E731
    if what in ("ethene", "ring"):
        for s in ((-0.35, 0.35) if what == "ethene" else (0,)):
            c.segment(at(-1.35, s), at(1.35, s), color=GOOD, width=1.4)
        if what == "ring":
            for s in (-1.35, 1.35):
                c.segment(at(s, 0), at(0, 2.0), color=OXY, width=1.4)
            bead(c, *at(0, 2.0), r, OXY)
        for s in (-1.35, 1.35):
            bead(c, *at(s, 0), r, GOOD)
    elif what == "oxygen":
        for s in (-0.95, 0.95):
            bead(c, *at(s, 0), r, OXY)
    elif what == "monoxide":
        bead(c, *at(-0.9, 0), r, ASH)
        bead(c, *at(0.9, 0), r, OXY)
    elif what == "dioxide":
        for s in (-1.8, 1.8):
            bead(c, *at(s, 0), r, OXY)
        bead(c, *at(0, 0), r, ASH)
    elif what == "hydrogen":
        for s in (-0.55, 0.55):
            c.circle(at(s, 0), 0.6 * r, n=24, fill="#FFFFFF", color="ink", width=0.8, layer=MARK)
    elif what == "water":
        for s in (-1, 1):
            c.circle(at(s, -0.75), 0.55 * r, n=24, fill="#FFFFFF", color="ink", width=0.8, layer=MARK)
        bead(c, *at(0, 0), r, OXY)
    else:
        raise ValueError(what)


def band(c, x0, y0, x1, y1, w, colour, k=0.65):
    """A band of the width w that runs from (x0, y0) to (x1, y1), level at both ends."""
    n = 30
    way = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * (1 - math.cos(math.pi * i / n)) / 2) for i in range(n + 1)]
    c.polygon([(x, y + w / 2) for x, y in way] + [(x, y - w / 2) for x, y in reversed(way)], fill=tint(colour, k), color=colour, width=0.7)


def smooth(points, n=30):
    """A curve through turning points: level at each of them."""
    out = []
    for (a, u), (b, v) in zip(points, points[1:], strict=False):
        out += [(a + (b - a) * i / n, u + (v - u) * (1 - math.cos(math.pi * i / n)) / 2) for i in range(n + 1)]
    return out


def bend(c, x, y, r, a, b, colour, kind=None, width=1.3, ry=None, arrow="->"):
    """An arrow along a circle from the angle a to the angle b."""
    ry = ry or r
    pts = [(x + r * math.cos(math.radians(a + (b - a) * i / 36)), y + ry * math.sin(math.radians(a + (b - a) * i / 36))) for i in range(37)]
    c.path(pts, color=colour, width=width, arrow=arrow, dash=kind or "solid")
    return pts


def graph(c, where, xr, yr, xt, yt, xname="", yname="", over=0.18, low=0.78, high=0.42, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    g = ph.Frame(c, xr, yr, box=where)
    g.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return g


def chain(c, x0, y, length, ink, branches=(), wave=0.1, n=160, width=1.8, seed=0.0):
    """A long chain as a wavy line, with branches (place between 0 and 1, height with sign, lean)."""
    at = lambda t: (x0 + length * t, y + wave * math.sin(9 * math.pi * t + seed) + 0.6 * wave * math.sin(23 * t + seed))     # noqa: E731
    c.path([at(i / n) for i in range(n + 1)], color=ink, width=width)
    for t, high, lean in branches:
        p = at(t)
        if abs(high) < 0.5:
            c.segment(p, (p[0] + lean, p[1] + high), color=ink, width=width)
        else:
            c.path([(p[0] + lean * i / 20 + 0.05 * math.sin(i * 0.9), p[1] + high * i / 20) for i in range(21)], color=ink, width=width)


W92 = 4.77                                                                               # the width of the figures with width=0.92

__all__ = [*_all, "ASH", "CHLOR", "CL2", "CO2", "COPPER", "DOWN", "E", "EO", "ETHENE", "FULL", "GOOD", "H2O", "HCL", "METAL", "NEW", "O2", "OLD_IN", "OLD_OUT", "OXY", "PLANT", "RING",
           "SHARE", "VC", "W92", "WATER", "ash_per_tonne", "band", "bead", "bend", "chain", "ethene_per_tonne", "f", "figure", "graph", "math", "molar", "molecule", "oxygen_per_tonne",
           "small", "smooth"]
