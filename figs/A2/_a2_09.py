"""Shared by the figures of A2, Chapter 9: the measured traces of the BMRB with the steps of their areas, the shape of a line under
exchange, and molecules as balls in which each H and each D carries its letter.

    s = Sheet(c, (0.7, 12.8, 1, 4), 11, 3, "proton", range(3, 12), AXIS)
    trace(c, s, 597, cut=0.3, hide=((3.6, 3.2),))        the measured curve, cut above 0.3 of its tallest point
    y = exchange(nu, 60, 133, 1)                         two equal places 60 Hz apart, 133 jumps in a second, lines of 1 Hz
    balls(c, "ethanol", 2, 3, last="D")                  ethanol with a D on its oxygen atom
"""

import csv
import math
from pathlib import Path

import numpy as np
from _a2 import GREY, MASS, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_spectra import Sheet, mass, proton

from chb.figlib import FULL, elements, figure, molecules, spectra

WIDE = 13.46
AXIS = "shift of the proton in ppm"
DATA = Path(__file__).resolve().parents[2] / "data/A2/bmrb-exchange/extract"
Signal = spectra.Signal
HEAVY, LIGHT, U = 0.34, 0.24, 0.6                          # the radii of the balls and the length of a bond, in centimetres


def table(name):
    """The rows of a file of the data set, as dictionaries."""
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def shifts(record):
    """The shifts of the list of a record, the largest first, as (shift, hydrogens)."""
    return sorted(((float(r["shift_ppm"]), int(r["hydrogens"])) for r in table("signals") if int(r["record"][-6:]) == record), reverse=True)


def areas(record):
    """The areas of a record as (from, to, area), the largest shift first."""
    rows = [(float(r["to_ppm"]), float(r["from_ppm"]), float(r["area"])) for r in table("areas") if int(r["record"][-6:]) == record]
    return sorted(rows, reverse=True)


def points(record):
    """The measured curve of a record as two arrays, shift and height, from left to right on the sheet."""
    rows = sorted(((float(r["shift_ppm"]), float(r["height"])) for r in table(f"trace-{record:06d}")), reverse=True)
    return np.array([r[0] for r in rows]), np.array([r[1] for r in rows])


def curve(c, s, x, y, colour=PROTON, width=0.9):
    """A curve on the sheet s from arrays of shifts and heights in shares of the sheet. Flat stretches lose their points."""
    pts = [(s.x(x[0]), s.y(y[0]))]
    for i in range(1, len(x) - 1):
        if max(abs(y[i] - y[i - 1]), abs(y[i + 1] - y[i])) > 0.002 or i % 40 == 0:
            pts.append((s.x(x[i]), s.y(y[i])))
    c.path([*pts, (s.x(x[-1]), s.y(y[-1]))], color=colour, width=width)


def trace(c, s, record, cut=1.0, top=0.9, hide=(), colour=PROTON, width=0.9):
    """The measured curve of a record on the sheet s. The height `cut` of the curve reaches `top` of the sheet, and higher points are
    cut off. hide are pairs (left, right) that stay flat."""
    x, y = points(record)
    keep = (x <= s.left) & (x >= s.right)
    x, y = x[keep], np.clip(y[keep], -0.06 * cut, cut) / cut * top
    for a, b in hide:
        y[(x <= a) & (x >= b)] = 0
    curve(c, s, x, y, colour, width)


def stairs(c, s, rows, low, high, colour="ink", digits=1):
    """The steps of the areas: rows are (left, right, area). The line runs from the height `low` of the sheet to `high`."""
    total, up, pts = sum(r[2] for r in rows), low, []
    for a, b, area in rows:
        pts += [(s.x(a), s.y(up)), (s.x(b), s.y(up + (high - low) * area / total))]
        c.text((s.x((a + b) / 2), s.y(up + (high - low) * area / total) + 0.25), STRUT + f"{area:.{digits}f}")
        up += (high - low) * area / total
    c.path([(pts[0][0] - 0.25, pts[0][1]), *pts, (pts[-1][0] + 0.25, pts[-1][1])], color=colour, width=0.8)


def exchange(nu, distance, k, line=1.0, share=0.5):
    """The signal at the frequencies nu (Hz from the middle) of a proton that jumps between two places `distance` hertz apart: k is the
    rate of leaving the first place, line the width of a line without jumps, share the share of the first place. These are the
    equations of motion with exchange, which Gutowsky and Holm solved for two places."""
    back, r = k * share / (1 - share), math.pi * line
    a = r + k + 2j * np.pi * (nu - distance / 2)
    b = r + back + 2j * np.pi * (nu + distance / 2)
    return np.real((share * (b + k) + (1 - share) * (a + back)) / (a * b - k * back))


def melted(c, box, distance, k, line, span, colour=PROTON, width=1.1, top=1.0):
    """The curve of `exchange` in the box (x0, x1, y0, y1), from +span to -span hertz, drawn to the full height."""
    x0, x1, y0, y1 = box
    f = span * np.sinh(np.linspace(-4, 4, 801)) / np.sinh(4)
    nu = np.unique(np.clip(np.concatenate([np.linspace(-span, span, 401), f, f + distance / 2, f - distance / 2]), -span, span))[::-1]
    y = exchange(nu, distance, k, line)
    y = y / y.max() * top
    c.path([(x0 + (span - a) / (2 * span) * (x1 - x0), y0 + b * (y1 - y0)) for a, b in zip(nu, y, strict=True)], color=colour, width=width)


def printed(c, s, rows, mhz=300, top=0.6, width=1.6, most=None):
    """An invented spectrum on the sheet s: rows are (shift, protons, couplings, width in Hz or None, colour or None). Each signal is a
    curve of its own colour over its own part of the sheet, and all have one scale. Gives the height of the tallest line."""
    parts = [(spectra.nmr([Signal(at, n, tuple(j))], mhz, w or width), at, w or width, ink or PROTON, n, j) for at, n, j, w, ink in rows]
    high = most or max(float(np.max(f(np.linspace(at - 0.2, at + 0.2, 4001)))) for f, at, *_ in parts)
    ends, x = [], np.linspace(s.left, s.right, 200)
    for f, at, w, ink, n, j in sorted(parts, key=lambda q: -q[1]):
        far = min((sum(a * b for a, b in j) / 2 + 12 * w) / mhz, 0.9)
        u = np.linspace(max(at - far, s.right), min(at + far, s.left), 1601)[::-1]
        y = np.asarray(f(u)) / high * top
        y = y - np.minimum(np.linspace(y[0], y[-1], len(y)), y)             # the feet stand on the axis
        curve(c, s, u, y, ink)
        ends.append((u[0], u[-1]))
    x = s.left
    for a, b in ends:
        if x > a:
            c.segment((s.x(x), s.y(0)), (s.x(a), s.y(0)), color=PROTON, width=0.9)
        x = min(x, b)
    c.segment((s.x(x), s.y(0)), (s.x(s.right), s.y(0)), color=PROTON, width=0.9)
    return high


def axes(c, box, xs, ys, xticks, yticks, xname, yname, xwords=None, ywords=None):
    """Two plain axes. Gives a function that turns a pair of values into a place in centimetres."""
    x0, x1, y0, y1 = box
    at = lambda u, v: (x0 + (u - xs[0]) / (xs[1] - xs[0]) * (x1 - x0), y0 + (v - ys[0]) / (ys[1] - ys[0]) * (y1 - y0))
    c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for i, t in enumerate(xticks):
        c.tick(at(t, ys[0]), (0, 1), length=5)
        c.text((at(t, 0)[0], y0 - 0.32), STRUT + (xwords[i] if xwords else f"{t:g}"), color="mutedtext")
    for i, t in enumerate(yticks):
        c.tick(at(xs[0], t), (1, 0), length=5)
        c.text((x0 - 0.15, at(0, t)[1]), STRUT + (ywords[i] if ywords else f"{t:g}"), pos="left", gap=0, color="mutedtext")
    c.text(((x0 + x1) / 2, y0 - 0.85), STRUT + xname)
    c.text((x0 - 0.1, y1 + 0.32), STRUT + yname, pos="right", gap=0)
    return at


def ball(c, x, y, symbol, r=None, ring=None):
    """One atom. H is white and D is grey, and both carry their letter. ring is the colour of a ring round it."""
    r = r or (LIGHT if symbol in "HD" else HEAVY)
    if ring:
        c.circle((x, y), r + 0.09, color=ring, fill=tint(ring, 0.75), width=1.6)
    if symbol in "HD":
        c.circle((x, y), r, color="ink", fill="white" if symbol == "H" else "#D1D5DB", width=0.6)
        c.text((x, y), symbol)
    else:
        elements.atom(c, (x, y), symbol, r=r, show="mark" if symbol == "O" else "none")


ETHANOL = (("H", -1.95, 0.0), ("H", -1.1, 0.88), ("H", -1.1, -0.88), ("C", -1.1, 0.0), ("H", 0.0, 0.88), ("H", 0.0, -0.88), ("C", 0.0, 0.0),
           ("O", 1.1, 0.0), ("last", 1.72, 0.6))


def balls(c, what, x, y, last="H", turn=0.0, ring=None, both=("D", "D")):
    """A molecule of balls: "ethanol", with the atom `last` on its oxygen atom, or "water", with the atoms `both`. ring marks the
    atom `last`. Gives the place of each hydrogen on oxygen."""
    a = math.radians(turn)
    at = lambda u, v: (x + U * (u * math.cos(a) - v * math.sin(a)), y + U * (u * math.sin(a) + v * math.cos(a)))
    if what == "ethanol":
        for s, u, v in ETHANOL:
            ball(c, *at(u, v), last if s == "last" else s, ring=ring if s == "last" else None)
        return [at(1.72, 0.6)]
    ends = [at(-0.68, -0.55), at(0.68, -0.55)]
    for s, p in zip(both, ends, strict=True):
        ball(c, *p, s, ring=ring if s == "H" else None)
    ball(c, x, y, "O")
    return ends


def frame(c, x0, y0, x1, y1, head="", colour=GREY):
    """A box with round corners and its head above it."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.8, fill="white")
    if head:
        c.text(((x0 + x1) / 2, y1 + 0.3), STRUT + head)


def tag(c, x, y, word, colour="ink", r=0.24):
    """A round tag with a letter."""
    c.circle((x, y), r, color=colour, fill="white", width=1.0)
    c.text((x, y), STRUT + word, color=colour)


def draw(c, name, x, y, bond=0.75, letters=(), h=(), highlight=(), color=None):
    """The skeletal formula of structures/name.yaml with its middle at (x, y). Gives the drawing, for its atoms from 1."""
    mol = molecules.structure(f"structures/{name}.yaml")
    show = mol.with_hydrogens(h) if h else mol
    xy = np.asarray(show.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, show, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, letters=letters,
                              highlight=highlight, color=color)


def heavy(c, first):
    """Write D for each 2H that was drawn after the item number `first` of the canvas."""
    marks = [i for i in range(first, len(c.items)) if c.items[i]["kind"] == "label" and "scriptstyle 2" in c.items[i]["text"]]
    for i in marks:
        p = np.asarray(c.items[i]["p"], float)
        near = min((it for it in c.items[first:] if it["kind"] == "label" and r"\mathrm{H}}" in it["text"]),
                   key=lambda it: np.linalg.norm(np.asarray(it["p"], float) - p))
        near["text"] = near["text"].replace(r"\smash{\mathrm{H}}", r"\smash{\mathrm{D}}")
    for i in reversed(marks):
        del c.items[i]


def counts(change, looks=8):
    """The share of the molecules with 0 to `looks` moments on the right side, when a molecule changes its side with the
    probability `change` before each new look."""
    now = {(0, 0): 0.5, (1, 1): 0.5}                       # (side, count of the moments on the right)
    for _ in range(looks - 1):
        new = {}
        for (side, n), p in now.items():
            for to, q in ((side, 1 - change), (1 - side, change)):
                new[to, n + to] = new.get((to, n + to), 0) + p * q
        now = new
    return [sum(p for (_, n), p in now.items() if n == m) for m in range(looks + 1)]


def amide(c, x, y, scale, theta, r=0.24):
    """N,N-dimethylmethanamide from the places of its record, with the part at the nitrogen atom turned by theta degrees about the bond
    between C and N. At 0 the frame lies in the page, C=O on the left and N on the right. Gives the places of the two CH3 carbons."""
    rec = molecules.structure("structures/n-n-dimethylmethanamide.yaml").record
    p = np.asarray(rec["space"]["xyz"], float)
    symbols = "CNCCO" + "H" * 7
    e = (p[1] - p[3]) / np.linalg.norm(p[1] - p[3])
    up = p[4] - p[3] - np.dot(p[4] - p[3], e) * e
    up /= np.linalg.norm(up)
    q = np.stack([(p - p[3]) @ e, (p - p[3]) @ up, (p - p[3]) @ np.cross(e, up)], axis=1)
    a = math.radians(theta)
    for i in (0, 2, 5, 6, 7, 8, 9, 10):                    # the two CH3 groups turn about the axis
        q[i] = [q[i][0], q[i][1] * math.cos(a) - q[i][2] * math.sin(a), q[i][1] * math.sin(a) + q[i][2] * math.cos(a)]
    at = [(x + scale * (u - 0.7), y + scale * v) for u, v, _ in q]
    bonds = [(0, 1), (1, 2), (1, 3), (3, 4), (0, 5), (0, 6), (0, 7), (2, 8), (2, 9), (2, 10), (3, 11)]
    order = [(q[i][2], "atom", i) for i in range(12)] + [((q[i][2] + q[j][2]) / 2 - 0.01, "bond", (i, j)) for i, j in bonds]
    for _, kind, what in sorted(order, key=lambda t: t[0]):
        if kind == "bond":
            c.segment(at[what[0]], at[what[1]], color="ink", width=2.0, layer=2)
        else:
            s = symbols[what]
            elements.atom(c, at[what], s, r=r * (0.62 if s == "H" else 1.0), show="none" if s in "CH" else "mark")
    return at[0], at[2]


__all__ = ["AXIS", "FULL", "GREY", "HEAVY", "LIGHT", "MASS", "PROTON", "RIGHT", "STRUT", "Sheet", "Signal", "U", "WIDE", "WRONG", "areas", "axes",
           "amide", "ball", "balls", "counts", "cross", "curve", "draw", "exchange", "figure", "frame", "heavy", "hook", "mass", "math", "melted", "molecules",
           "np", "page", "points", "printed", "proton", "shifts", "sign", "stairs", "strip", "table", "tag", "tint", "trace"]
