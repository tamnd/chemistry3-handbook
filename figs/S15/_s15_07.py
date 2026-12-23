"""Shared by the figures of S15, Chapter 7: slices of bread and of cheese, a sandwich, a plate, one sum with two reagents, bars, axes, and the
line of the gas with its corner.

run() is the sum of the chapter: it finds what runs out, what is made and what is left, and every number of a figure comes from it. What runs
out has a dashed border in all figures.
"""

import math

from _s15 import COUNTS, GREY, MARK, STRUT, runs_out
from _s15_03 import molar
from _s15_06 import group

from chb.figlib import FILL, tint
from chb.figlib import chem as ch
from chb.figlib import particles as pt

CRUST, CRUMB, CHEESE = "#A9652B", "#F3DDB3", "#F6C445"       # real colours: the edge of the bread, its inside, the cheese
MASS = {s: molar(dict(pt.atoms_of(s))) for s in ("H2", "O2", "H2O", "CO2", "N2", "NH3", "NaHCO3", "HCl", "CaCO3", "Fe", "S", "FeS", "C")}
VINEGAR = 50.2 * 0.05 / (2 * 12.01 + 4 * 1.008 + 2 * 16.00)  # mol of acetic acid in 50 mL of vinegar of 5 percent
CORNER, FLAT = VINEGAR * MASS["NaHCO3"], VINEGAR * MASS["CO2"]
assert f"{VINEGAR:.4f} {CORNER:.2f} {FLAT:.2f}" == "0.0418 3.51 1.84"


# ---------------------------------------------------------------------------------------------------------------- the sum
def run(use, make, have):
    """use and make are the large numbers, have the moles at the start. Gives (what runs out, made, left, rounds)."""
    first = min(use, key=lambda s: have[s] / use[s])
    k = have[first] / use[first]
    return first, {s: n * k for s, n in make.items()}, {s: 0.0 if s == first else have[s] - n * k for s, n in use.items()}, k


def gas(soda, acid=VINEGAR):
    """Grams of CO2 from so many grams of soda and so many moles of acid."""
    return min(soda / MASS["NaHCO3"], acid) * MASS["CO2"]


# ------------------------------------------------------------------------------------------------------------------- food
def bread(c, x, y, s=1.0):
    """A slice of bread from the front with its middle at (x, y), 1.1 s wide and high."""
    def edge(k):
        w, h = 0.55 * s * k, 0.55 * s * k
        low = [(x - 0.84 * w, y - h), (x + 0.84 * w, y - h), (x + 0.84 * w, y + 0.15 * h)]
        right = [(x + 0.62 * w + 0.38 * w * math.cos(math.radians(a)), y + 0.52 * h + 0.42 * h * math.sin(math.radians(a))) for a in range(-40, 101, 20)]
        left = [(2 * x - u, v) for u, v in reversed(right)]
        return [*low, *right, *left, (x - 0.84 * w, y + 0.15 * h)]
    c.path(edge(1.0), closed=True, width=0.6, fill=CRUST)
    c.path(edge(0.84), closed=True, color=None, fill=CRUMB)


def cheese(c, x, y, s=1.0):
    """A slice of cheese with three holes, 0.9 s wide."""
    r = 0.45 * s
    c.rounded_rect(x - r, y - r, x + r, y + r, 0.08 * s, width=0.7, fill=CHEESE)
    for u, v, q in ((-0.4, 0.35, 0.18), (0.35, 0.1, 0.24), (-0.2, -0.45, 0.15)):
        c.circle((x + u * r, y + v * r), q * r, n=20, width=0.4, fill=tint(CRUST, 0.45))


def sandwich(c, x, y, s=1.0):
    """A sandwich from the side: bread, cheese, bread, 1.3 s wide and 0.7 s high."""
    w = 0.65 * s
    c.rounded_rect(x - w, y - 0.35 * s, x + w, y - 0.09 * s, 0.07 * s, width=0.7, color=CRUST, fill=CRUMB)
    c.rounded_rect(x - w * 1.06, y - 0.09 * s, x + w * 1.06, y + 0.07 * s, 0.03 * s, width=0.6, fill=CHEESE)
    c.rounded_rect(x - w, y + 0.07 * s, x + w, y + 0.35 * s, 0.1 * s, width=0.7, color=CRUST, fill=CRUMB)


def rows(c, x, y, n, cols, dx, dy, draw):
    """n things in rows of cols round the middle (x, y). draw(c, u, v) draws one of them."""
    lines = math.ceil(n / cols)
    for i in range(n):
        k, j = divmod(i, cols)
        inrow = min(cols, n - k * cols)
        draw(c, x + (j - (inrow - 1) / 2) * dx, y + ((lines - 1) / 2 - k) * dy)


def ellipse(c, x, y, a, b, **how):
    c.path([(x + a * math.cos(math.radians(t)), y + b * math.sin(math.radians(t))) for t in range(0, 360, 6)], closed=True, **how)


def plate(c, x, y, r=1.0, empty=False):
    """A plate seen from above. empty=True gives it the dashed border of a thing that has run out."""
    c.circle((x, y), r, width=0.8, fill=tint(GREY, 0.88))
    c.circle((x, y), 0.7 * r, color="muted", width=0.6, fill="white")
    if empty:
        runs_out(c, x - 1.12 * r, y - 1.12 * r, x + 1.12 * r, y + 1.12 * r)


# ----------------------------------------------------------------------------------------------------------- bars and axes
def bar(c, x0, y0, x1, y1, colour, dash=False, k=0.55, sign=""):
    """A bar. dash=True is a part that is left over: pale with an edge of small dashes, and with no fill."""
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if dash:
        c.path(pts, closed=True, color=None, fill=tint(colour, 0.9), layer=FILL)
        for k in range(1, int((x1 - x0 + y1 - y0) / 0.28)):          # thin lines across: left over, also without colour
            d = 0.28 * k
            a = (x0 + max(0.0, d - (y1 - y0)), y0 + min(d, y1 - y0))
            b = (x0 + min(d, x1 - x0), y0 + max(0.0, d - (x1 - x0)))
            c.segment(a, b, color=tint(colour, 0.35), width=0.5, layer=FILL)
        c.path(pts, closed=True, width=0.8)
    else:
        c.path(pts, closed=True, width=0.8, fill=tint(colour, k))
    if sign:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), STRUT + sign)


def key(c, x, y, words, colour=MARK):
    """The key of a hatched bar."""
    bar(c, x, y - 0.16, x + 0.55, y + 0.16, colour, dash=True)
    c.text((x + 0.65, y), STRUT + words, pos="right", gap=1)


class Axes:
    """Axes on squared ground: x from 0 to a, y from 0 to b, with the lower left corner at (x0, y0) and the size w by h."""

    def __init__(self, c, x0, y0, w, h, a, b, xstep=1.0, ystep=0.5, xnum=1.0, ynum=0.5, digits=1, across="soda, g", up=r"CO$_2$, g"):
        self.x0, self.y0, self.sx, self.sy = x0, y0, w / a, h / b
        for k in range(round(a / xstep) + 1):
            c.segment((self.x(k * xstep), y0), (self.x(k * xstep), y0 + h), color="light", width=0.5)
        for k in range(round(b / ystep) + 1):
            c.segment((x0, self.y(k * ystep)), (x0 + w, self.y(k * ystep)), color="light", width=0.5)
        for k in range(round(a / xnum) + 1):
            c.text((self.x(k * xnum), y0 - 0.1), f"{k * xnum:g}", pos="below", gap=1)
        for k in range(round(b / ynum) + 1):
            c.text((x0 - 0.1, self.y(k * ynum)), f"{k * ynum:.{digits}f}" if k else "0", pos="left", gap=1)
        c.arrow((x0, y0), (x0 + w + 0.35, y0), width=1.0)
        c.arrow((x0, y0), (x0, y0 + h + 0.35), width=1.0)
        if across:
            c.text((x0 + w / 2, y0 - 0.75), across)
        if up:
            c.text((x0 + 0.15, y0 + h + 0.3), up, pos="right")

    def x(self, v):
        return self.x0 + v * self.sx

    def y(self, v):
        return self.y0 + v * self.sy

    def at(self, u, v):
        return self.x(u), self.y(v)


def corner(c, ax, acid=VINEGAR, end=5.0, colour=COUNTS, width=1.7, gas_of=None):
    """The line up to the corner and flat after it. Gives the corner (soda, gas)."""
    m = acid * MASS["NaHCO3"]
    p = (m, gas(m, acid))
    c.path([ax.at(0, 0), ax.at(*p), ax.at(end, p[1])], color=colour, width=width)
    return p


def dot(c, x, y, colour=MARK, r=0.09, fill=None):
    c.circle((x, y), r, n=24, color=colour, width=0.9, fill=fill or colour)


def plus(c, x, y, r=0.1, colour="ink"):
    """A small cross for a point that was measured or invented."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=1.1)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=1.1)


AFTER = {"A": (6, 0), "B": (6, 2), "C": (3, 2), "D": (10, 0)}      # molecules of HCl and of H2 in the four boxes of a problem


def after_box(c, x, y, hcl, h2):
    """A box of 3.5 by 2.8 cm with its lower left corner at (x, y), with so many molecules of HCl and of H2."""
    ch.box(c, x, y, x + 3.5, y + 2.8)
    group(c, x + (1.75 if not h2 else 1.25), y + 1.4, "HCl", hcl, 0.2, 3 if hcl > 6 else 2, 0.12, 0.62)
    if h2:
        group(c, x + 2.9, y + 1.4, "H2", h2, 0.2, 1, dy=0.75)


__all__ = ["AFTER", "CHEESE", "CORNER", "CRUMB", "CRUST", "FLAT", "MASS", "VINEGAR", "Axes", "after_box", "bar", "bread", "cheese", "corner", "dot", "ellipse", "gas", "key", "plate",
           "plus", "rows", "run", "sandwich"]
