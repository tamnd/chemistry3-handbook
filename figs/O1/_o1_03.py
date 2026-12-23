"""Shared by the figures of O1, Chapter 3 "Where the Electrons Are": the acids of the table of IUPAC, the light spots that a
reader paints on a structure, and small drawings.

    pka("chloroethanoic acid")          # 2.866, from data/O1/acids-o1
    paint(c, d, {2: -1, 1: 0.6, 6: 1})  # atoms of the drawing d, from 1: rich below zero, poor above it
"""

import csv
import math
import os

import numpy as np
from _o1 import POOR, PT, RICH, RIGHT, STRUT, WRONG, both, cross, hook, page, put, state, tint

from chb.figlib import models, molecules
from chb.figlib.tikz import FILL

HERE = os.path.dirname(os.path.abspath(__file__))


def table_of(path):
    """The rows of a table, by its path from the root of the book."""
    with open(os.path.join(HERE, "..", "..", *path.split("/")), encoding="utf-8") as f:
        return list(csv.DictReader(f))


ACIDS = {r["acid"]: float(r["pKa"]) for r in table_of("data/O1/acids-o1/extract/acids.csv")}


def pka(name):
    return ACIDS[name]


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def under(c, d, text, drop=0.45, colour="mutedtext"):
    """Words under a drawing, in its middle."""
    x0, y0, x1, _ = d.box
    words(c, (x0 + x1) / 2, y0 - drop, text, colour)


def way(c, x, y, length=0.9, colour="ink"):
    """The arrow from one step to the next, with its left end at x."""
    c.path([(x, y), (x + length, y)], color=colour, width=0.8, arrow="->")
    return x + length


def sign(c, x, y, plus, colour, r=0.1, width=1.4):
    c.segment((x - r, y), (x + r, y), color=colour, width=width)
    if plus:
        c.segment((x, y - r), (x, y + r), color=colour, width=width)


def paint(c, d, spots, r=0.33, away=None, signs=True):
    """Light spots behind the atoms of a drawing: {number of the atom: strength}. Below zero is rich, red with a minus; above
    zero is poor, blue with a plus. away has the direction of a sign in degrees, for a sign that would meet a bond. signs=False
    leaves the signs out, where the drawing has its formal charges."""
    middle = np.mean([np.asarray(p, float) for p in d.at], axis=0)
    for n, s in spots.items():
        p = np.asarray(d.at[n - 1], float)
        colour = POOR if s > 0 else RICH
        c.circle(p, r, n=48, fill=tint(colour, 0.92 - 0.42 * abs(s)), color=None, layer=FILL)
        if not signs:
            continue
        v = p - middle
        a = math.radians((away or {}).get(n, math.degrees(math.atan2(v[1], v[0]))))
        sign(c, *(p + (r + 0.13) * np.array([math.cos(a), math.sin(a)])), s > 0, colour)


def cloud(c, centre, axes, turn, tilt, at, scale, colour=RICH, k=0.62, opacity=0.75):
    """The outline of an egg in space: its middle and three half axes in angstroms, seen as models.molecule sees a molecule.
    Gives a piece with its depth for the `more` of models.molecule."""
    p, z, f = models._place(np.asarray(centre, float), turn, tilt, at, scale)
    flat = models.view(np.asarray(axes, float), turn, tilt) - models.view(np.zeros((3, 3)), turn, tilt)
    m = flat[:, :2].T @ flat[:, :2]
    w, u = np.linalg.eigh(m)
    t = np.linspace(0, 2 * np.pi, 90, endpoint=False)
    ring = (u * np.sqrt(np.maximum(w, 0))) @ np.stack([np.cos(t), np.sin(t)])
    pts = np.asarray(p) + scale * f * ring.T
    return z, lambda: c.polygon(pts, fill=tint(colour, k), color=colour, width=0.6, opacity=opacity)


def heads(c, x, y, length=0.8):
    """The sign with two heads between two drawings of one molecule, with its left end at x."""
    c.path([(x, y), (x + length, y)], color="ink", width=0.8, arrow="<->")
    return x + length


def mixed(c, x, y, share, size=0.85, spots=True):
    """The ethanoate ion with its carbon atom at (x, y): the second line and the charge of the two drawings, mixed. share is
    the part of the drawing with the double bond at the upper oxygen, from 0 to 1."""
    p = np.array([x, y])
    top, low = p + size * np.array([0.5, 0.866]), p + size * np.array([0.5, -0.866])
    for q, second in ((top, share), (low, 1 - share)):
        if spots:
            c.circle(q, 0.3, n=48, fill=tint(RICH, 1 - 0.55 * (1 - second)), color=None, layer=FILL)
        u = (q - p) / size
        n = np.array([-u[1], u[0]])
        a, b = p + 0.17 * u, q - 0.22 * u
        c.segment(a, b, color="ink", width=1.0)
        if second > 0:
            d = 0.095 * (n if q[1] < y else -n)
            c.path([a + 1.0 * d, b + 1.0 * d], color=tint("#111827", 0.75 * (1 - second)), width=1.0, dash=None if second == 1 else "dashed")
        words(c, *q, "O")
    words(c, *p, "C")
    c.segment(p - (0.17, 0), p - (0.62, 0), color="ink", width=1.0)
    words(c, x - 0.68, y, r"$\mathrm{CH_3}$", pos="left")
    return top, low


def bar(c, x0, x1, y, h, colour, k=0.55):
    c.polygon([(x0, y - h / 2), (x1, y - h / 2), (x1, y + h / 2), (x0, y + h / 2)], fill=tint(colour, k), color=colour, width=0.7)


def table(c, x, y, widths, rows, leading=0.52, colours=None, head=True):
    """A small table with its upper left corner at (x, y). rows are lists of strings; the first one is the head."""
    edges = np.concatenate([[0], np.cumsum(widths)]) + x
    for i, row in enumerate(rows):
        yy = y - (i + 0.5) * leading
        for j, t in enumerate(row):
            colour = (colours or {}).get((i, j), "mutedtext" if head and i == 0 else "ink")
            if j == 0:
                words(c, edges[0] + 0.08, yy, t, colour, "right")
            else:
                words(c, (edges[j] + edges[j + 1]) / 2, yy, t, colour)
        if i == 0 and head:
            c.segment((edges[0], yy - leading / 2), (edges[-1], yy - leading / 2), color="muted", width=0.6)
    return y - len(rows) * leading


__all__ = ["ACIDS", "POOR", "PT", "RICH", "RIGHT", "STRUT", "WRONG", "bar", "both", "cloud", "cross", "heads", "hook", "mixed", "molecules", "page", "paint",
           "pka", "put", "sign", "state", "table", "table_of", "tint", "under", "way", "words"]


def tag(c, d, h, letter, off=(0.17, -0.16)):
    """The small letter of a hydrogen atom that a question asks for: h is the number of the hydrogen in the drawing."""
    p = d.at[h - 1]
    c.text((p[0] + off[0], p[1] + off[1]), letter, color=RIGHT, pos="center", gap=0, size="footnotesize")


def hydrogens(mol, order):
    """The numbers that the hydrogens of the atoms `order` get in a drawing with h=order: [(atom, hydrogen), ...]."""
    full = mol.with_hydrogens(order)
    return [(b.a + 1, b.b + 1) if b.a < b.b else (b.b + 1, b.a + 1) for b in full.bonds if max(b.a, b.b) >= len(mol.atoms)]
