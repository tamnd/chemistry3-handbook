"""Shared by the figures of Chapter 9 of B2: words, axes, tables, and the molecules that carry nitrogen.

    page(c, FULL, 2.6)
    amino(c, (1, 2), "valine")                   # an amino acid as an ion at pH 7.4
    amino(c, (6, 2), "valine", top="O")          # its twin with C=O
    tail(c, (1, 5), "citrulline")                # the end of a molecule of the urea cycle, the rest is R

All lengths are centimetres on the page. The hand of the molecules is left out. A place is the one of the first carbon atom.
"""

import math

from _b2 import (
    BOOKS,
    GREY,
    PHOSPHATE,
    RIGHT,
    STRUT,
    WRONG,
    adp,
    atp,
    books,
    carbon,
    cross,
    hook,
    note,
    page,
    phosphate,
    tint,
    tray,
)
from _b2_map import NITROGEN
from chb.figlib import molecules
from chb.molecule import read

__all__ = [
    "BOOKS", "GREY", "INK", "METAL", "NITROGEN", "OXYGEN", "PHOSPHATE", "RIGHT", "SECOND", "STRUT", "WATER", "WRONG", "Graph", "adp", "amino", "atp", "ball", "books", "carbon", "cross",
    "disc", "hand", "helper", "hook", "level", "lines", "many", "molecule", "note", "page", "phosphate", "step", "table", "tail", "tint", "tray", "words",
]

INK = "#334155"
METAL = "#94A3B8"
WATER = "#DBEAFE"
OXYGEN = "#B91C1C"
SECOND = "#B45309"                       # the nitrogen that comes on aspartate
STEP, HALF = math.sqrt(0.75), 0.5


def words(c, x, y, t, colour="ink", pos="center"):
    c.text((x, y), STRUT + (f"${t}$" if t[:1] == "-" else t.replace(" %", r"\,\%")), pos=pos, color=colour, gap=0)


def lines(c, x, y, rows, colour="ink", pos="center", down=0.42):
    for k, t in enumerate(rows):
        words(c, x, y - down * k, t, colour, pos)


class Graph:
    """Two axes with ticks in the box (x, y, wide, high). Ticks are numbers or pairs (number, word). Call it for a place."""

    def __init__(self, c, xr, yr, place, xt, yt, xlabel, ylabel, logx=False, logy=False, arrows=False):
        self.fx, self.fy = (math.log10 if logx else float), (math.log10 if logy else float)
        self.xr, self.yr, self.p = [self.fx(v) for v in xr], [self.fy(v) for v in yr], place
        x, y, w, h = place
        c.path([(x, y + h), (x, y), (x + w, y)], color=INK, width=0.9)
        for v in xt:
            v, t = v if isinstance(v, tuple) else (v, f"{v:,}")
            p = self(v, yr[0])[0]
            c.segment((p, y), (p, y - 0.1), color=INK, width=0.7)
            words(c, p, y - 0.32, t)
        for v in yt:
            v, t = v if isinstance(v, tuple) else (v, f"{v:,}")
            q = self(xr[0], v)[1]
            c.segment((x, q), (x - 0.1, q), color=INK, width=0.7)
            words(c, x - 0.18, q, t, pos="left")
        words(c, x + w / 2, y - 0.78, xlabel)
        words(c, x - 0.1, y + h + 0.34, ylabel, pos="right")

    def __call__(self, u, v):
        x, y, w, h = self.p
        return x + w * (self.fx(u) - self.xr[0]) / (self.xr[1] - self.xr[0]), y + h * (self.fy(v) - self.yr[0]) / (self.yr[1] - self.yr[0])


def many(f, x0, x1, n=300):
    return [(x0 + (x1 - x0) * k / n, f(x0 + (x1 - x0) * k / n)) for k in range(n + 1)]


def table(c, x0, top, wide, rows, row=0.62, first="left", head=True, colours=None):
    """A table with the widths of its columns. A cell is a string or a list of lines. Gives the y of the middle of each row."""
    total, y, mid = sum(wide), top, []
    for k, cells in enumerate(rows):
        deep = max(len(t) if isinstance(t, list) else 1 for t in cells)
        h = row + 0.42 * (deep - 1)
        if k == 0 and head:
            c.polygon([(x0, y), (x0 + total, y), (x0 + total, y - h), (x0, y - h)], fill=tint(GREY, 0.85), color=None)
        x = x0
        for j, t in enumerate(cells):
            t = t if isinstance(t, list) else [t]
            ink = colours.get((k, j), "ink") if colours else "ink"
            for i, s in enumerate(t):
                yy = y - h / 2 + 0.42 * ((len(t) - 1) / 2 - i)
                if j == 0 and first == "left":
                    words(c, x + 0.12, yy, s, ink, "right")
                else:
                    words(c, x + wide[j] / 2, yy, s, ink)
            x += wide[j]
        mid.append(y - h / 2)
        y -= h
        c.segment((x0, y), (x0 + total, y), color=INK if k == 0 and head else METAL, width=0.9 if k == 0 and head else 0.5)
    c.segment((x0, top), (x0 + total, top), color=INK, width=0.9)
    return mid


def disc(c, p, colour=NITROGEN, r=0.3):
    """A soft disc behind an atom."""
    c.circle(p, r, fill=tint(colour, 0.72), color=None, layer=0)


def molecule(c, at, smiles, places, bond=0.72, under=(), **more):
    """A molecule from its SMILES with the places of its atoms in bond lengths. under is a list of (number of the atom, colour).
    Gives the places on the page."""
    m = read(smiles)
    m.xy = [(x * STEP, y) for x, y in places]
    if len(m.xy) != len(m.atoms):
        raise ValueError(f"{smiles}: {len(m.atoms)} atoms and {len(m.xy)} places")
    p = [(at[0] + bond * x, at[1] + bond * y) for x, y in ((a - m.xy[0][0], b - m.xy[0][1]) for a, b in m.xy)]
    for n, ink in under:
        disc(c, p[n - 1], ink)
    molecules.skeletal(c, m, at=at, bond=bond, **more)
    return p


# the side chain behind the carbon atom beside the acid group: SMILES and places, in steps of the zigzag
SIDES = {
    "alanine": ("C", [(2, 0)]),
    "valine": ("C(C)C", [(2, 0), (3, 0.5), (2, -1)]),
    "leucine": ("CC(C)C", [(2, 0), (3, 0.5), (4, 0), (3, 1.5)]),
    "aspartate": ("CC(=O)[O-]", [(2, 0), (3, 0.5), (3, 1.5), (4, 0)]),
    "glutamate": ("CCC(=O)[O-]", [(2, 0), (3, 0.5), (4, 0), (5, 0.5), (4, -1)]),
    "glutamine": ("CCC(=O)N", [(2, 0), (3, 0.5), (4, 0), (5, 0.5), (4, -1)]),
}
TOPS = {"N": "[NH3+]", "O": "=O", "OH": "O", "N2": "=[NH2+]"}


def amino(c, at, name, top="N", bond=0.72, colour=NITROGEN, shine=True, side=None, **more):
    """An amino acid as an ion, or its twin with top="O". at is the place of the carbon atom of the acid group. The atoms are
    numbered 1 C, 2 O, 3 O-, 4 C beside the acid group, 5 N or O, and then the side chain."""
    s, xy = side or SIDES[name]
    mark = [(5, colour)] if shine and top != "OH" and top != "O" else [(5, OXYGEN)] if shine and top == "O" else []
    return molecule(c, at, f"C(=O)([O-])C({TOPS[top]}){s}", [(0, 0), (-1, 0.5), (0, -1), (1, 0.5), (1, 1.5), *xy], bond, mark, **more)


TAILS = {
    "ornithine": ("C[NH3+]", [(0, 0), (1, 0.5)]),
    "citrulline": ("CNC(=O)N", [(0, 0), (1, 0.5), (2, 0), (2, -1), (3, 0.5)]),
    "arginine": ("CNC(=[NH2+])N", [(0, 0), (1, 0.5), (2, 0), (2, -1), (3, 0.5)]),
    "argininosuccinate": ("CNC(=[NH2+])NC(C(=O)[O-])CC(=O)[O-]",
                          [(0, 0), (1, 0.5), (2, 0), (2, -1), (3, 0.5), (4, 0), (5, 0.5), (5, 1.5), (6, 0), (4, -1), (5, -1.5), (5, -2.5), (6, -1)]),
}


def tail(c, at, name, bond=0.72, under=(), **more):
    """The end of a molecule of the urea cycle. at is the place of the carbon atom that carries the end, and R is the rest."""
    p = molecule(c, at, *TAILS[name], bond, under, **more)
    c.text((at[0] - 0.27, at[1] - 0.13), "$R$", gap=0)
    return p


RING = [(-2.652, -1.656), (-1.786, -1.156), (-0.92, -1.656), (-0.054, -1.156), (-0.054, -0.156), (0.812, 0.344), (1.678, -0.156), (2.544, 0.344),
        (3.044, -0.522), (2.044, 1.21), (3.41, 0.844), (-0.92, 0.344), (-0.92, 1.344), (-1.786, 1.844), (-1.786, -0.156), (-2.652, 0.344)]


def helper(c, at, full=False, bond=0.72, **more):
    """Pyridoxal phosphate with its aldehyde, or with full=True the same molecule with an amino group. at is the middle of the ring."""
    m = "Cc1[nH+]cc(COP(=O)([O-])[O-])c(" + ("C[NH3+]" if full else "C=O") + ")c1[O-]"
    dx, dy = RING[0][0] + 0.92, RING[0][1] + 0.656
    return molecule(c, (at[0] + bond * dx, at[1] + bond * dy), m, [(x / STEP, y) for x, y in RING], bond, [(14, NITROGEN if full else OXYGEN)], **more)


def level(c, x, y, wide, high, share, colour, words_below=None, line=None):
    """A vessel with a level. share is the level from 0 to 1, line is the share of the dashed healthy level."""
    c.polygon([(x, y), (x + wide, y), (x + wide, y + share * high), (x, y + share * high)], fill=tint(colour, 0.45), color=None, layer=0)
    c.path([(x, y + high), (x, y), (x + wide, y), (x + wide, y + high)], color=INK, width=1.2)
    if line is not None:
        c.segment((x - 0.12, y + line * high), (x + wide + 0.12, y + line * high), color=GREY, width=1.1, dash="dashed")
    if words_below:
        lines(c, x + wide / 2, y - 0.3, [words_below] if isinstance(words_below, str) else words_below)


def hand(c, x, y, full, wide=1.5):
    """The helper as a box with one hand: C=O when it is empty, or an amino group. (x, y) is the middle of the box."""
    ink = NITROGEN if full else OXYGEN
    c.rounded_rect(x - wide / 2, y - 0.32, x + wide / 2, y + 0.32, 0.14, color=INK, width=1.1, fill=tint(GREY, 0.88))
    words(c, x, y, "helper")
    disc(c, (x, y + 0.95), ink, 0.34)
    for s in (0,) if full else (-0.045, 0.045):
        c.segment((x + s, y + 0.32), (x + s, y + 0.72), color=INK, width=1.0)
    c.text((x, y + 0.95), r"$\mathrm{NH_3^+}$" if full else r"$\mathrm{O}$", gap=0, color=ink)


def step(c, x, y, t, colour=INK):
    """The number of a step in a small circle."""
    c.circle((x, y), 0.23, fill="white", color=colour, width=1.1, layer=3)
    c.text((x, y), STRUT + str(t), gap=0, color=colour)


def ball(c, x, y, t="N", colour=NITROGEN, r=0.2):
    """An atom in a count, with its letter."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.8, layer=3)
    c.text((x, y), rf"\textbf{{{t}}}", gap=0, color="white")
