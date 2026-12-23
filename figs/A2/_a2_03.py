"""Shared by the figures of A2, Chapter 3: the records of Empa, molecules whose heavy atoms have a dark ring, the pattern of a
number of halogen atoms, rings for computed heights, the table of two draws, and the random rule of the moving figure.

    for at, height in record("CH3BR", 3): ...            peaks of the data set, with 100 for the tallest
    balls(c, "bromomethane", 3, 2, 0.3, heavy=True)      a molecule with the heavy isotope of its halogen
    halogens(2, 1)                                       [62.0, 100, 44.9, 6.2]: two chlorine atoms and one bromine atom
"""

import math
import re
from pathlib import Path

import numpy as np
from _a2 import GREY, MASS, RIGHT, STRUT, WRONG, cross, hook, page, strip, tint
from _a2_numbers import ISOTOPES, exact, pattern
from _a2_spectra import Sheet, mass

from chb import molecule as mo
from chb.figlib import FULL, figure, molecules
from chb.figlib import elements, models

WIDE = 13.46
INK, STEEL, PAPER = "#1F2328", "#94A3B8", "#FAFAF9"
DATA = Path(__file__).resolve().parents[2] / "data/A2/empa-ei/extract"
CL, BR, C13 = 0.2424, 0.4931, 0.0107


def record(name, least=0.0, lo=0.0, hi=1e9):
    """The peaks of a record as pairs (m/z, percent of the tallest) with at least `least` percent, from lo to hi."""
    text = (DATA / f"MSBNK-Empa_Air_Pollution-EAP__{name}.txt").read_text(encoding="utf-8")
    rows = [r.split() for r in text.split("PK$PEAK:")[1].splitlines()[1:] if r.startswith("  ")]
    most = max(float(r[1]) for r in rows)
    out = [(float(r[0]), 100 * float(r[1]) / most) for r in rows]
    return [(m, h) for m, h in out if h >= least and lo <= m <= hi]


def group(name, *numbers):
    """The heights of a few whole numbers of a record."""
    peaks = {round(m): h for m, h in record(name)}
    return [(n, peaks[n]) for n in numbers]


def shares(*heavy):
    """The shares of the ions with 0, 1, 2 ... heavy atoms. heavy has one share for each atom."""
    now = [1.0]
    for q in heavy:
        now = [a * (1 - q) + b * q for a, b in zip([*now, 0.0], [0.0, *now], strict=True)]
    return now


def halogens(chlorine, bromine):
    """The pattern with 100 for the tallest peak, in steps of two units."""
    p = shares(*[CL] * chlorine, *[BR] * bromine)
    return [100 * x / max(p) for x in p]


def tex(name, charge=""):
    """A formula for text in a figure, with small numbers."""
    return re.sub(r"(\d+)", r"$_{\1}$", name) + (f"$^{{{charge}}}$" if charge else "")


def dark(c, spot, r):
    """The dark ring of a heavy atom, with a white gap between the ball and the ring."""
    gap = max(0.05, 0.16 * r)
    c.circle(spot, r + 0.5 * gap, n=48, color="white", width=2.0)
    c.circle(spot, r + gap, n=48, color=INK, width=1.8)


def balls(c, name, x, y, s=0.4, turn=0.0, tilt=0.0, heavy=False, spin=0.0, show=False):
    """The molecule of structures/name.yaml as balls that touch, with its middle at (x, y). s is the length of an angstrom in
    centimetres. heavy gives its halogen atoms a dark ring. The balls show the kind of the atom and not its true size."""
    c.fixed = 1.0
    full, xyz = mo.solid(molecules.structure(f"structures/{name}.yaml"))
    at = models.view(np.asarray(xyz, float), turn, tilt)
    at = at - (at.max(axis=0) + at.min(axis=0)) / 2
    k = math.radians(spin)
    for i, (u, v, z) in sorted(enumerate(at), key=lambda p: p[1][2]):
        symbol = full.atoms[i].symbol
        spot = (x + s * (u * math.cos(k) - v * math.sin(k)), y + s * (u * math.sin(k) + v * math.cos(k)))
        r = s * (0.62 if symbol == "H" else 0.86 if symbol == "C" else 1.05)
        elements.atom(c, spot, symbol, r, "symbol" if show and symbol in ("Cl", "Br") else "none")
        if heavy and symbol in ("Cl", "Br"):
            dark(c, spot, r)


def halogen(c, x, y, r, symbol, heavy=False, words=None):
    """One atom from the bag: a ball with its mass number, and a dark ring when it is the heavy one."""
    elements.atom(c, (x, y), symbol, r, "none")
    if heavy:
        dark(c, (x, y), r)
    if words:
        c.text((x, y), STRUT + words, color="white" if symbol == "Br" else "ink")


def ring(c, s, at, height, r=0.1):
    """A computed height on the sheet s."""
    c.circle((s.x(at), s.y(height / 100)), r, n=28, color=INK, fill="white", width=1.4)


def scale(c, s, marks=(0, 50, 100), words="percent", gap=0.32):
    """A line for the height at the left of the sheet s."""
    x0, _, y0, y1 = s.box
    c.segment((x0, y0), (x0, y1), color="ink", width=0.6)
    for h in marks:
        c.tick((x0, s.y(h / 100)), (1, 0), length=5)
        c.text((x0 - 0.12, s.y(h / 100)), STRUT + f"{h:g}", pos="left", gap=0, color="mutedtext")
    if words:
        c.text((x0 - 0.75, y1 + gap), STRUT + words, pos="right", gap=0)


def small(c, box, heights, step=2, room=1.0, width=3.0, numbers=False, digits=0, first=0):
    """A pattern without an axis of numbers: bars at 0, step, 2 step ... in a box, with the heights above them."""
    s = Sheet(c, box, first - room, first + step * (len(heights) - 1) + room, "mass", (), "", MASS, mark=False)
    for k, h in enumerate(heights):
        s.bar(first + k * step, h / 100, width=width)
        if numbers:
            s.name(first + k * step, h / 100, f"{h:.{digits}f}")
    return s


def square(c, x0, y0, side, tops, lefts, chances, sums, lit):
    """The table of two draws. tops and lefts are functions that draw the ball of a column or a row at a place. chances and sums
    are 2 by 2 tables of words, and lit has the fields (row, column) with a common mass."""
    for r in range(2):
        lefts(r, x0 - 0.75, y0 + side * (1.5 - r))
        tops(r, x0 + side * (r + 0.5), y0 + 2 * side + 0.72)
        for k in range(2):
            on = (r, k) in lit
            x, y = x0 + side * k, y0 + side * (1 - r)
            c.polygon([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], color="ink", width=0.8, fill=tint(MASS, 0.78) if on else "white")
            c.text((x + side / 2, y + side / 2 + 0.24), STRUT + r"\textbf{" + sums[r][k] + "}", size="large")
            c.text((x + side / 2, y + side / 2 - 0.36), STRUT + chances[r][k])


def draws(run, count, share=CL):
    """How many of `count` molecules with two atoms have no, one or two heavy atoms: the random rule of Park and Miller. The moving
    figure interactive/toss-and-stack has the same rule."""
    x, seen = 7919 * run + 13, [0, 0, 0]
    for _ in range(20):
        x = x * 16807 % 2147483647
    for _ in range(count):
        k = 0
        for _ in range(2):
            x = x * 16807 % 2147483647
            k += x < share * 2147483647
        seen[k] += 1
    return seen


def bottle(c, x, y, w, h):
    """A closed steel bottle for gas that stands on y, with a cap over its valve. Gives the height of its shoulder."""
    n, s = 0.16 * w, y + 0.8 * h
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, s)]
    pts += [(x + n + (w / 2 - n) * math.cos(t), s + 0.11 * h * math.sin(t)) for t in np.linspace(0, math.pi / 2, 14)[1:]]
    pts += [(x - n - (w / 2 - n) * math.sin(t), s + 0.11 * h * math.cos(t)) for t in np.linspace(0, math.pi / 2, 14)]
    c.rounded_rect(x - 1.5 * n, s + 0.1 * h, x + 1.5 * n, y + h, 0.06, color="ink", width=0.9, fill="#64748B")
    c.polygon(pts, color="ink", width=0.9, fill=STEEL)
    return s


__all__ = ["BR", "C13", "CL", "FULL", "GREY", "INK", "ISOTOPES", "MASS", "PAPER", "RIGHT", "STEEL", "STRUT", "Sheet", "WIDE", "WRONG", "balls",
           "bottle", "cross", "draws", "exact", "figure", "group", "halogen", "halogens", "hook", "mass", "math", "np", "page", "pattern",
           "record", "ring", "scale", "shares", "small", "square", "strip", "tex", "tint"]
