"""Shared by the figures of F7, Chapter 9: which vibrations light can see. The rows come from _f7_groups.py and the measured places from the
data folders F7/two-lights, F7/fundamentals and F7/platinum-chlorine. No row and no place is typed twice.

    seen("SF6")                 # the places in the infrared and in Raman light, as two lists
    lights("D3h")               # the rows of x, y, z and the rows of the squares and products
    two_lights(c, x, 4, *seen("SF6"))   # both lists on one line, infrared upward and Raman light downward
"""

import csv
import math
from pathlib import Path

import numpy as np
from _f7 import group, page, row, tint  # noqa: F401
from _f7_01 import cross, hook  # noqa: F401
from _f7_08 import (AMMONIA, CLASS, ETHENE, FLAT, GROUP, HEAD, METHANE, RIGHT, ROWS, SHAKE, SIXFOLD, SQUARE, STRETCH, WATER, WRONG, X, Y, Z,  # noqa: F401
                    act, ball_and_stick, chars, colour, counted, fall, formula, move, polar, ruler, spot3, square, stay_on, whole)
from _f7_08 import SIZE as BALL
from _f7_groups import held

from chb.figlib import elements  # noqa: F401

INFRARED, RAMAN, DIPOLE = "#9A3412", "#0E7490", "#4338CA"                          # the two lights, and the arrow from minus to plus
MORE, LESS = "#C2410C", "#1D4ED8"                                                # above zero and below zero, always with the signs + and -
UNIT = r"\mathrm{cm^{-1}}"
DATA = Path(__file__).resolve().parents[2] / "data" / "F7"
BALL.setdefault("Cl", 0.3)

LINE = [(0, 0, 0), (0, -1.16, 0), (0, 1.16, 0)]                                  # carbon dioxide on the page: C, O, O
TOGETHER = np.array([[0, 0, 0], [0, -1, 0], [0, 1, 0]], float)
AGAINST = np.array([[0, 1, 0], [0, -0.375, 0], [0, -0.375, 0]])                   # the masses 12 and 16 keep the middle at rest
BEND = np.array([[0, 0, 1], [0, 0, -0.375], [0, 0, -0.375]])
STICKS = [(0, 1), (0, 2)]


def read(folder, name):
    with open(DATA / folder / "extract" / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def seen(molecule):
    """The places that were seen in the infrared and in Raman light (Shimanouchi 1972)."""
    lines = [r for r in read("two-lights", "lines") if r["molecule"] == molecule]
    assert lines, molecule
    return tuple(sorted(float(v) for r in lines for v in r[k].split() if v != "ia") for k in ("infrared", "raman"))


def places(molecule):
    """The place and the row of each vibration in the database, from the lowest."""
    return sorted((float(r["wavenumber_cm-1"]), r["row"]) for r in read("fundamentals", "fundamentals") if r["molecule"] == molecule)


def lights(g):
    """The rows of infrared light and the rows of Raman light in a group."""
    home = held(g)
    infrared = [r for r in ROWS[g] if set(home[r]) & {"x", "y", "z"}]
    raman = [r for k, r in enumerate(ROWS[g]) if k == 0 or set(home[r]) - {"x", "y", "z", "R_x", "R_y", "R_z", "Rx", "Ry", "Rz"}]
    return infrared, raman


def spread(xs, gap, lo, hi):
    """Places for labels as near to xs as possible, with at least this gap between two of them."""
    order, at = sorted(range(len(xs)), key=lambda i: xs[i]), sorted(xs)
    for _ in range(400):
        for i in range(len(at) - 1):
            d = gap - (at[i + 1] - at[i])
            if d > 1e-6:
                at[i], at[i + 1] = at[i] - d / 2, at[i + 1] + d / 2
        at = [min(max(v, lo), hi) for v in at]
    out = [0.0] * len(xs)
    for i, v in zip(order, at, strict=True):
        out[i] = v
    return out


def bars(c, x, y, values, up=True, color=INFRARED, height=0.75, gap=0.86, lo=0.6, hi=13.0, digits=0, wide=2.6, words=None):
    """One list as bars on a line, with a number at each bar. A thin line leads from the bar to a number that had to give way."""
    s = 1 if up else -1
    at = spread([x(v) for v in values], gap, lo, hi)
    for k, (v, q) in enumerate(zip(values, at, strict=True)):
        c.segment((x(v), y), (x(v), y + s * height), color=color, width=wide)
        c.segment((x(v), y + s * (height + 0.04)), (q, y + s * (height + 0.3)), color="muted", width=0.6)
        c.label((q, y + s * (height + 0.5)), words[k] if words else f"{v:.{digits}f}" if digits else str(math.floor(v + 0.5)), pos="center", size="small", color=color)


def two_lights(c, x, y, infrared, raman, ends=(0.6, 13.0), names=True, **kw):
    """The two lists on one line: infrared upward, Raman light downward."""
    c.segment((ends[0], y), (ends[1], y), width=1.1)
    bars(c, x, y, infrared, True, INFRARED, **kw)
    bars(c, x, y, raman, False, RAMAN, **kw)
    if names:
        c.text((ends[0] - 0.15, y + 0.25), "infrared", pos="left", gap=0, size="small", color=INFRARED)
        c.text((ends[0] - 0.15, y - 0.27), "Raman", pos="left", gap=0, size="small", color=RAMAN)


def tiles(c, at, f, half=1.2, n=12, edge=True):
    """A pattern f(x, y) on the square from -1 to 1 as small boxes: orange above zero, blue below."""
    s = 2 * half / n
    v = [[f(-1 + (2 * i + 1) / n, -1 + (2 * j + 1) / n) for i in range(n)] for j in range(n)]
    top = max(abs(w) for line in v for w in line)
    for j, line in enumerate(v):
        i = 0
        while i < n:                                                              # boxes of one shade in a line make one strip
            k = i
            while k + 1 < n and abs(line[k + 1] - line[i]) < 1e-9 * top:
                k += 1
            if abs(line[i]) > 1e-9 * top:
                p = (at[0] - half + i * s, at[1] - half + j * s)
                square(c, p, (p[0] + (k + 1 - i) * s, p[1] + s), color=None, fill=tint(MORE if line[i] > 0 else LESS, 1 - 0.12 - 0.68 * abs(line[i]) / top))
            i = k + 1
    if edge:
        square(c, (at[0] - half, at[1] - half), (at[0] + half, at[1] + half), width=1.0)


def sign(c, p, plus, size=0.13):
    """The sign + or - on a pattern."""
    c.segment((p[0] - size, p[1]), (p[0] + size, p[1]), width=1.7)
    if plus:
        c.segment((p[0], p[1] - size), (p[0], p[1] + size), width=1.7)


def pull(c, start, way, long, color=DIPOLE, width=2.6):
    """The arrow of the dipole moment, or a small ring when there is none."""
    if abs(long) < 0.05:
        c.circle(start, 0.09, color=color, fill="white", width=1.5)
        return
    n = math.hypot(*way)
    e = (way[0] / n * long / 2, way[1] / n * long / 2)
    c.arrow((start[0] - e[0], start[1] - e[1]), (start[0] + e[0], start[1] + e[1]), color=color, width=width)


def wave(c, p, q, color, height=0.13, turns=8, width=1.4):
    """Light on its way from p to q."""
    n, d = np.array(q, float) - np.array(p, float), math.dist(p, q)
    e = n / d
    side, stop = np.array((-e[1], e[0])), d - 0.32
    t = np.linspace(0, 1, 14 * turns + 1)
    pts = [np.array(p) + stop * s * e + height * math.sin(2 * math.pi * turns * s) * side for s in t]
    c.path([tuple(v) for v in pts], color=color, width=width)
    c.arrow(tuple(pts[-1]), tuple(q), color=color, width=width)


def pair(c, at, symbols, deg=0.0, long=0.62, r=0.24):
    """A molecule of two or three atoms on a line, with its middle at `at`."""
    n = len(symbols)
    spots = [(at[0] + (k - (n - 1) / 2) * long * math.cos(math.radians(deg)), at[1] + (k - (n - 1) / 2) * long * math.sin(math.radians(deg))) for k in range(n)]
    c.segment(spots[0], spots[-1], width=1.3)
    for p, s in zip(spots, symbols, strict=True):
        elements.atom(c, p, s, r)
    return spots


def check():
    want = {"C2v": 3, "C3v": 2, "C4v": 2, "D3h": 2, "Td": 1, "C2h": 2, "D2h": 3, "D4h": 2, "Oh": 1}
    for g, n in want.items():
        a, b = lights(g)
        assert len(a) == n and list(ROWS[g])[0] in b
        both = set(a) & set(b)
        assert (not both) == any(name == "i" for _, name in HEAD[g]), (g, both)


check()
