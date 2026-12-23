"""Shared by the figures of S15, Chapter 6: a line with coloured numbers, molecules in rows and in boxes, a balance, a person who reads.

A line is written as in the text, "2 H2 + O2 -> 2 H2O". eq() counts its atoms first, and a line that is not balanced is an error unless
check=False says that it is meant so. The large numbers are orange, and small=True makes the small ones blue.
"""

import math
import re

from _s15 import BUILDS, COUNTS, GREY, MARK, STRUT, pocket_scale
from _s15_03 import molar

from chb.figlib import FILL, tint
from chb.figlib import chem as ch
from chb.figlib import particles as pt

M = {s: molar(dict(pt.atoms_of(s))) for s in ("H2", "O2", "H2O", "CO2", "CH4", "C3H8", "C8H18", "NaHCO3", "Fe2O3", "Fe", "CO", "N2", "NH3")}

# ---------------------------------------------------------------------------------------- molecules that chem.py does not have
_D, _E = 0.78, 0.67                               # the distance of two heavy balls, and of a heavy ball and a ball of hydrogen


def _ch(x, at):
    """The balls of hydrogen round a carbon or nitrogen at (x, 0), at the given angles."""
    return [("H", x + _E * math.cos(math.radians(a)), _E * math.sin(math.radians(a))) for a in at]


_ACID = [("C", 0.0, 0.0), *_ch(0.0, (90, 180, 270)), ("C", _D, 0.0), ("O", _D * 1.5, _D * 0.87), ("O", _D * 1.5, -_D * 0.87)]
SHAPES = {
    "C3H8": [("C", 0.0, 0.0), *_ch(0.0, (90, 180, 270)), ("C", _D, 0.0), *_ch(_D, (90, 270)), ("C", 2 * _D, 0.0), *_ch(2 * _D, (0, 90, 270))],
    "H2O2": [("O", 0.0, 0.0), ("O", _D, 0.0), *_ch(0.0, (142,)), *_ch(_D, (-38,))],
    "N2H6": [("N", 0.0, 0.0), *_ch(0.0, (90, 180, 270)), ("N", _D, 0.0), *_ch(_D, (0, 90, 270))],     # drawn only to show a mistake
    "CH3COOH": [*_ACID, ("H", _D * 1.5 + _E, -_D * 0.87)],
    "CH3COO-": _ACID,
    "HCO3-": [("C", 0.0, 0.0), *[("O", _D * math.cos(math.radians(a)), _D * math.sin(math.radians(a))) for a in (90, 210, 330)],
              ("H", _D * math.cos(math.radians(210)) - _E, _D * math.sin(math.radians(210)))],
}


def mol(c, x, y, species, r=0.26, turn=0.0, show="mark"):
    """One molecule with its middle at (x, y)."""
    ch.molecule(c, (x, y), species, r=r, turn=turn, show=show, shapes=SHAPES)


def wide(species, r=0.26):
    """The width of a molecule that is not turned."""
    b = pt._balls(species, SHAPES)
    return 2 * max(x + pt.radius(s) for s, x, _ in b) * r / 0.5


def group(c, x, y, species, n, r=0.26, cols=1, dx=0.16, dy=0.7):
    """n molecules in rows of `cols`, with the middle of the whole group at (x, y)."""
    w, rows = wide(species, r) + dx, math.ceil(n / cols)
    for i in range(n):
        k, j = divmod(i, cols)
        inrow = min(cols, n - k * cols)
        mol(c, x + (j - (inrow - 1) / 2) * w, y + ((rows - 1) / 2 - k) * dy, species, r)


def line(c, x, y, items, r=0.26, gap=0.2, cols=1, dy=0.7):
    """Molecules and signs in a row round the middle (x, y): items is a list of ("H2", 2), "+" and "->". Gives the x of each item."""
    w = [(wide(i[0], r) * min(cols, i[1]) + 0.16 * (min(cols, i[1]) - 1)) if isinstance(i, tuple) else 0.35 if i == "+" else 0.9 for i in items]
    u, at = x - (sum(w) + gap * (len(w) - 1)) / 2, []
    for i, v in zip(items, w, strict=True):
        m = u + v / 2
        if isinstance(i, tuple):
            group(c, m, y, *i, r=r, cols=cols, dy=dy)
        elif i == "+":
            c.label((m, y), "+", pos="center", size="Large")
        else:
            c.arrow((u, y), (u + v, y), color=MARK, width=1.4)
        at.append(m)
        u += v + gap
    return at


def crowd(c, x0, y0, x1, y1, molecules, r=0.24, seed=1, fill=None, gap=None):
    """A box with molecules at places from a seed: {"H2": 2, "O2": 1}. Gives the vessel."""
    v = ch.box(c, x0, y0, x1, y1, fill=fill)
    return ch.fill(c, v, molecules, r=r, seed=seed, shapes=SHAPES, gap=gap)


# --------------------------------------------------------------------------------------------------------------- lines with numbers
def fm(species, small=False):
    """A formula as math, its small numbers in blue with small=True."""
    s = re.sub(r"\((s|l|g|aq)\)$", "", species)
    out = re.sub(r"\d+", lambda d: "_{" + (rf"\textcolor[HTML]{{{BUILDS[1:]}}}{{{d[0]}}}" if small else d[0]) + "}", s)
    tail = species[len(s):]
    return rf"\mathrm{{{out}}}" + (rf"\,\mathrm{{{tail}}}" if tail else "")


HOLE = r"\boxed{\phantom{0}}"


def parse(text):
    """The two sides of a line as lists of (number, species). The number is None for an empty place."""
    sides = []
    for side in text.split("->"):
        terms = []
        for t in side.split(" + "):
            p = t.split()
            terms.append((1, p[0]) if len(p) == 1 else (None if p[0] == "_" else float(p[0]) if "." in p[0] else int(p[0]), p[1]))
        sides.append(terms)
    return sides


def atoms(terms):
    """The atoms of a side: {"H": 4, "O": 2}."""
    out = {}
    for n, s in terms:
        for a, k in pt.atoms_of(re.sub(r"\((s|l|g|aq)\)$", "", s)).items():
            out[a] = out.get(a, 0) + n * k
    return out


def eq(text, small=False, check=True, arrow=r"\;\to\;"):
    """A line as math, with orange large numbers. Its atoms are counted first."""
    a, b = parse(text)
    if check:
        assert atoms(a) == atoms(b), text

    def side(terms):
        out = []
        for n, s in terms:
            k = HOLE + r"\," if n is None else "" if n == 1 else rf"\textcolor[HTML]{{{COUNTS[1:]}}}{{{n:g}}}\,"
            out.append(k + fm(s, small))
        return " + ".join(out)
    return side(a) + arrow + side(b)


def write(c, x, y, tex, size="Large", **how):
    """A line of math with its middle at (x, y). The canvas gets its size, because it cannot guess it with the colours in it."""
    seen = re.sub(r"\\textcolor\[HTML\]\{\w+\}|\\(mathrm|boxed|phantom|to|;|,)|[{}_$\\ ]", "", tex)
    k = {"": 1.0, "large": 1.1, "Large": 1.25, "LARGE": 1.5, "Huge": 2.2}[size]
    c.label((x, y), tex, pos="center", size=size, box=(k * (0.155 * len(seen) + 0.6 * (r"\to" in tex) + 0.15 * tex.count("+")), 0.42 * k), **how)


# --------------------------------------------------------------------------------------------------------------------- things
def way(c, knots, colour=MARK, width=1.3):
    """An arrow along a smooth line through the knots."""
    pts = []
    for i in range(len(knots) - 1):
        q = [knots[max(i - 1, 0)], knots[i], knots[i + 1], knots[min(i + 2, len(knots) - 1)]]
        for t in [k / 8 for k in range(8)]:
            pts.append(tuple(0.5 * (2 * q[1][d] + (q[2][d] - q[0][d]) * t + (2 * q[0][d] - 5 * q[1][d] + 4 * q[2][d] - q[3][d]) * t ** 2
                                    + (3 * q[1][d] - q[0][d] - 3 * q[2][d] + q[3][d]) * t ** 3) for d in (0, 1)))
    c.path([*pts, knots[-1]], color=colour, width=width, arrow="->")


def person(c, x, y, colour=GREY, h=1.7):
    """A head and shoulders with the middle of the foot at (x, y)."""
    w = 0.62 * h
    c.path([(x + w * math.cos(math.radians(a)), y + 0.5 * h * math.sin(math.radians(a))) for a in range(0, 181, 10)], closed=True, width=0.9, fill=tint(colour, 0.6))
    c.circle((x, y + 0.72 * h), 0.24 * h, width=0.9, fill=tint(colour, 0.8))


def says(c, x, y, w, h, lines, tip, colour=GREY):
    """A bubble with its middle at (x, y) and a tail to the point tip."""
    c.path([(x - 0.18, y - h / 2 + 0.02), tip, (x + 0.18, y - h / 2 + 0.02)], width=0.8, color=colour, fill="white")
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.16, width=0.9, color=colour, fill="white")
    for k, t in enumerate(lines):
        c.text((x, y + 0.42 * ((len(lines) - 1) / 2 - k)), STRUT + t)


def balance(c, x, y, w=4.6, tilt=0.0):
    """A balance with its foot at (x, y). tilt is how far the left pan stands under the middle. Gives the places of the two pans."""
    top = y + 1.15
    c.path([(x - 0.45, y), (x + 0.45, y), (x, top)], closed=True, width=0.9, fill=tint("ink", 0.8))
    a, b = (x - w / 2, top - tilt), (x + w / 2, top + tilt)
    c.segment(a, b, width=2.0)
    for p in (a, b):
        c.rounded_rect(p[0] - 1.0, p[1] + 0.02, p[0] + 1.0, p[1] + 0.13, 0.04, width=0.8, fill=tint("ink", 0.62))
    return (a[0], a[1] + 0.13), (b[0], b[1] + 0.13)


def cross(c, x, y, r=0.16, colour="#B91C1C"):
    """The sign for wrong."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=2.0)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=2.0)


def tick(c, x, y, r=0.16, colour=MARK):
    """The sign for right."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + r)], color=colour, width=2.0)


def bars(c, x, y, values, high, w=0.8, step=1.4, fills=None, words=None, names=None):
    """Bars that stand on y, the first with its middle at x. high is the height of 1. Gives the middles."""
    out = []
    for k, v in enumerate(values):
        u = x + k * step
        c.path([(u - w / 2, y), (u + w / 2, y), (u + w / 2, y + v * high), (u - w / 2, y + v * high)], closed=True, width=0.8, fill=(fills or [tint(MARK, 0.6)] * 9)[k])
        if words:
            c.text((u, y + v * high + 0.25), STRUT + words[k])
        if names:
            c.label((u, y - 0.3), names[k], pos="center")
        out.append(u)
    return out


def flesh(c, x0, y0, x1, y1, colour=GREY, k=0.9):
    """A light ground without an edge."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(colour, k), layer=FILL)


def candle(c, x, y, h, flame=True, w=0.7):
    """A candle with the middle of its foot at (x, y)."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.06, width=0.9, fill=tint("#D4A017", 0.75))
    c.segment((x, y + h), (x, y + h + 0.16), width=1.0)
    if flame:
        c.path([(x + 0.13 * math.sin(math.radians(a)) * (1 - 0.35 * math.cos(math.radians(a))), y + h + 0.36 - 0.27 * math.cos(math.radians(a))) for a in range(0, 360, 12)],
               closed=True, width=0.6, fill=tint("#F59E0B", 0.25))


__all__ = ["HOLE", "M", "SHAPES", "atoms", "balance", "bars", "candle", "cross", "crowd", "eq", "flesh", "fm", "group", "line", "mol", "parse", "person",
           "pocket_scale", "says", "tick", "way", "wide", "write"]
