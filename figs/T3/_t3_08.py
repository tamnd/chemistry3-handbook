"""Shared by the figures of T3, Chapter 8: what is left after a time, the store with a steady input, the curves of a test of 28 days, the
table of `data/T3/ready-in-28-days`, and the drawings of a molecule, a tail, foam, water and a clock.

A place where life can begin is blue-green, and a sign that stops it is red. Each number is computed here, and an `assert` compares it
with the text. The curves of the test are drawn by our own formula, and the figures say so.
"""

import csv
import math
import random
from pathlib import Path

from _t3 import FILL, GREY, MARK, RIGHT, STRUT, WATER, WRONG, tint
from _t3_numbers import ALL, READY, RULE_CLEARS, RULE_RIGHT, RULE_YES, molar

MUD, FOAM = "#7A5C3E", "#9FB4C7"
ROOT = Path(__file__).resolve().parents[2]
YEAR = 365.25


# ---------------------------------------------------------------------------------------------- times
def left(t, half):
    """The share that is left after the time t."""
    return 0.5 ** (t / half)


assert [round(100 * left(5, h)) for h in (1, 5, 28, 180)] == [3, 50, 88, 98]


def half_at(half20, temp):
    """The half-life in water of another temperature, if the rate doubles for ten degrees."""
    return half20 * 2 ** ((20 - temp) / 10)


assert [round(half_at(5, t)) for t in (20, 10, 5)] == [5, 10, 14]


def store(rate, half, t=None):
    """The store with a steady input, at the time t or in the end."""
    end = rate * half / math.log(2)
    return end if t is None else end * (1 - left(t, half))


assert [round(store(1, h), 1) for h in (5, 28, 180)] == [7.2, 40.4, 259.7] and round(store(1, 10 * YEAR)) == 5269


def test_curve(day, start, speed, top):
    """Percent of the theoretical oxygen that has been used: nothing until the day `start`, then a rise to `top`."""
    return 0.0 if day <= start else top * (1 - math.exp(-speed * (day - start)))


# ---------------------------------------------------------------------------------------------- oxygen of a soap
SOAP = molar("C12H25NaO4S")                                        # sodium dodecyl sulfate
OXYGEN_OF_SOAP = 18 * molar("O2") / SOAP                           # C12H25NaSO4 + 18 O2 -> 12 CO2 + 12 H2O + NaHSO4
assert round(SOAP, 1) == 288.4 and round(OXYGEN_OF_SOAP, 2) == 2.00 and round(10 * 0.6 * OXYGEN_OF_SOAP, 1) == 12.0


# ---------------------------------------------------------------------------------------------- the table of 1055 substances
def table():
    """The rows of the table as dicts with whole numbers, and `ready` as True or False."""
    with open(ROOT / "data/T3/ready-in-28-days/extract/signs.csv", encoding="utf8") as f:
        return [{**{k: int(v) for k, v in r.items() if k not in ("part", "class")}, "part": r["part"], "ready": r["class"] == "RB"} for r in csv.DictReader(f)]


def rule(r):
    """The rule of the chapter: no halogen, no carbon with four carbon neighbours, no nitro group on a ring, some oxygen, at most one ring."""
    return r["nX"] == 0 and r["NssssC"] == 0 and r["nArNO2"] == 0 and r["nO"] >= 1 and r["nCIR"] <= 1


def four_counts(rows, yes):
    """Right yes, wrong yes, wrong no, right no."""
    n = [0, 0, 0, 0]
    for r in rows:
        n[(0 if r["ready"] else 1) if yes(r) else (2 if r["ready"] else 3)] += 1
    return n


COUNTS = [RULE_RIGHT, RULE_YES - RULE_RIGHT, READY - RULE_RIGHT, RULE_CLEARS]
assert COUNTS == [263, 124, 93, 575] == four_counts(table(), rule) and sum(COUNTS) == ALL


# ---------------------------------------------------------------------------------------------- molecules
# name: atoms (x, y, sign), bonds (from, to, order). The places were computed once with RDKit; the length of a bond is 1.
MOLS = {
    "chlorobenzene": ([(1.5, 0, 'Cl'), (0.5, 0, ''), (0, 0.87, ''), (-1, 0.87, ''), (-1.5, 0, ''), (-1, -0.87, ''), (0, -0.87, '')],
        [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 2), (4, 5, 1), (5, 6, 2), (6, 1, 1)]),
    "neopentyl glycol": ([(-1.5, -0.87, 'OH'), (-1, 0, ''), (0, 0, ''), (0, 1, ''), (0, -1, ''), (1, 0, ''), (1.5, -0.87, 'OH')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 1), (2, 4, 1), (2, 5, 1), (5, 6, 1)]),
    "nitrobenzene": ([(1.5, 0, 'NO2'), (0.5, 0, ''), (0, 0.87, ''), (-1, 0.87, ''), (-1.5, 0, ''), (-1, -0.87, ''), (0, -0.87, '')],
        [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 2), (4, 5, 1), (5, 6, 2), (6, 1, 1)]),
    "methyl benzoate": ([(-2.29, 0.53, ''), (-1.3, 0.66, 'O'), (-0.69, -0.13, ''), (-1.07, -1.06, 'O'), (0.31, 0, ''), (0.92, -0.79, ''), (1.91,
        -0.66, ''), (2.29, 0.27, ''), (1.68, 1.06, ''), (0.69, 0.92, '')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 2), (2, 4, 1), (4, 5, 2), (5, 6, 1), (6, 7, 2), (7, 8, 1), (8, 9, 2), (9, 4, 1)]),
    "hexanol": ([(-2.6, -0.25, ''), (-1.73, 0.25, ''), (-0.87, -0.25, ''), (0, 0.25, ''), (0.87, -0.25, ''), (1.73, 0.25, ''), (2.6, -0.25, 'OH')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1)]),
    "hexanoic acid": ([(-2.59, -0.33, ''), (-1.68, 0.1, ''), (-0.86, -0.48, ''), (0.04, -0.06, ''), (0.86, -0.63, ''), (1.77, -0.21, ''), (1.86,
        0.79, 'O'), (2.59, -0.79, 'OH')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 2), (5, 7, 1)]),
    "dimethyl terephthalate": ([(-3.58, 0.47, ''), (-2.58, 0.58, 'O'), (-1.99, -0.22, ''), (-2.39, -1.14, 'O'), (-0.99, -0.11, ''), (-0.4,
        -0.92, ''), (0.59, -0.8, ''), (0.99, 0.11, ''), (0.4, 0.92, ''), (-0.59, 0.8, ''), (1.99, 0.22, ''), (2.39, 1.14, 'O'), (2.58, -0.58, 'O'),
        (3.58, -0.47, '')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 2), (2, 4, 1), (4, 5, 1), (5, 6, 2), (6, 7, 1), (7, 8, 2), (8, 9, 1), (7, 10, 1), (10, 11, 2), (10, 12, 1),
            (12, 13, 1), (9, 4, 2)]),
    "phenylphenol": ([(3, 0, 'OH'), (2, 0, ''), (1.5, 0.87, ''), (0.5, 0.87, ''), (0, 0, ''), (0.5, -0.87, ''), (1.5, -0.87, ''), (-1, 0, ''),
        (-1.5, 0.87, ''), (-2.5, 0.87, ''), (-3, 0, ''), (-2.5, -0.87, ''), (-1.5, -0.87, '')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 2), (3, 4, 1), (4, 5, 2), (5, 6, 1), (4, 7, 1), (7, 8, 2), (8, 9, 1), (9, 10, 2), (10, 11, 1), (11, 12, 2),
            (6, 1, 2), (12, 7, 1)]),
    "MTBE": ([(-1.3, 0, ''), (-0.43, 0.5, 'O'), (0.43, 0, ''), (0.93, 0.87, ''), (-0.07, -0.87, ''), (1.3, -0.5, '')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 1), (2, 4, 1), (2, 5, 1)]),
    "chloronitrobenzene": ([(-1.3, -1, 'Cl'), (-0.43, -0.5, ''), (0.43, -1, ''), (1.3, -0.5, ''), (1.3, 0.5, ''), (0.43, 1, ''), (-0.43, 0.5,
        ''), (-1.3, 1, 'NO2')],
        [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 2), (4, 5, 1), (5, 6, 2), (6, 7, 1), (6, 1, 1)]),
    "diethyl malonate": ([(-3.46, -0.75, ''), (-2.6, -0.25, ''), (-1.73, -0.75, 'O'), (-0.87, -0.25, ''), (-0.87, 0.75, 'O'), (0, -0.75, ''),
        (0.87, -0.25, ''), (0.87, 0.75, 'O'), (1.73, -0.75, 'O'), (2.6, -0.25, ''), (3.46, -0.75, '')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 2), (3, 5, 1), (5, 6, 1), (6, 7, 2), (6, 8, 1), (8, 9, 1), (9, 10, 1)]),
    "tetramethylbutanol": ([(-1.37, 0.87, ''), (-0.87, 0, ''), (-0.37, -0.87, ''), (-1.73, -0.5, ''), (0, 0.5, ''), (0.87, 0, ''), (0.37, -0.87,
        ''), (1.37, 0.87, ''), (1.73, -0.5, 'OH')],
        [(0, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1), (4, 5, 1), (5, 6, 1), (5, 7, 1), (5, 8, 1)]),
    "hexane": ([(-2.17, -0.14, ''), (-1.28, 0.32, ''), (-0.45, -0.23, ''), (0.45, 0.23, ''), (1.28, -0.32, ''), (2.17, 0.14, '')],
        [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)]),
}



def mol(c, x, y, name, s=0.5, colour="ink", marks=None, width=1.1):
    """A molecule of MOLS with its middle at (x, y) and bonds of s cm. marks: number of an atom -> colour of a spot under it."""
    atoms, bonds = MOLS[name]
    at = [(x + s * a, y + s * b) for a, b, _ in atoms]
    for k, ink in (marks or {}).items():
        c.circle(at[k], 0.42 * s + 0.06, fill=tint(ink, 0.7), color=None, layer=FILL)
    middle = (sum(p[0] for p in at) / len(at), sum(p[1] for p in at) / len(at))
    for i, j, order in bonds:
        p, q = at[i], at[j]
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        a = 0.2 if atoms[i][2] else 0.0
        b = 0.2 if atoms[j][2] else 0.0
        p, q = (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1])
        c.segment(p, q, color=colour, width=width)
        if order == 2:
            near = [at[m] for t in bonds for m in t[:2] if (i in t[:2] or j in t[:2]) and m not in (i, j)] or [middle]
            side = sum(-u[1] * (m[0] - p[0]) + u[0] * (m[1] - p[1]) for m in near)
            n = 0.13 * s if side >= 0 else -0.13 * s
            t = 0.12 * s
            c.segment((p[0] - n * u[1] + t * u[0] * (a == 0), p[1] + n * u[0] + t * u[1] * (a == 0)), (q[0] - n * u[1] - t * u[0] * (b == 0), q[1] + n * u[0] - t * u[1] * (b == 0)), color=colour, width=width)
    for (px, py), (_, _, sign) in zip(at, atoms, strict=True):
        if sign:
            turn = sign == "OH" and px < middle[0] - 0.2 * s
            text = {"NO2": "NO$_2$", "OH": "HO" if turn else "OH"}.get(sign, sign)
            shift = 0.0 if len(sign) == 1 or sign == "Cl" else -0.1 if turn else 0.1 if sign == "OH" else 0.22 if px >= middle[0] else 0.1
            c.text((px + shift, py), STRUT + text, pos="center", color=colour, size="small", gap=0)
    return at


def tail(c, x, y, n, step=0.42, branches=(), colour="ink", width=1.4, rise=0.13, up=0.42):
    """A tail of n carbon atoms as a zigzag to the right from (x, y). branches: numbers of the atoms with one branch, or (number, 2).
    Gives the places of the atoms."""
    pts = [(x + i * step, y + (rise if i % 2 else -rise)) for i in range(n)]
    c.path(pts, color=colour, width=width)
    for b in branches:
        i, two = b if isinstance(b, tuple) else (b, 1)
        p, s = pts[i], 1 if i % 2 else -1
        if two == 1:
            c.segment(p, (p[0], p[1] + s * up), color=colour, width=width)
        else:
            c.segment(p, (p[0] - 0.2, p[1] + s * up), color=colour, width=width)
            c.segment(p, (p[0] + 0.2, p[1] + s * up), color=colour, width=width)
    return pts


def head(c, x, y, s=0.42, colour="ink", width=1.4, sign="$^{-}$O$_3$S"):
    """A benzene ring with a sulfonate group to the left of it. The ring ends at (x, y) on its right side."""
    m = (x - s, y)
    pts = [(m[0] + s * math.cos(math.pi * k / 3), m[1] + s * math.sin(math.pi * k / 3)) for k in range(6)]
    c.path([*pts, pts[0]], color=colour, width=width)
    c.circle(m, 0.6 * s, color=colour, width=0.8 * width)
    c.segment(pts[3], (pts[3][0] - 0.3, y), color=colour, width=width)
    c.text((pts[3][0] - 0.34, y), STRUT + sign, pos="left", color=colour, gap=0)
    return pts[0]


# ---------------------------------------------------------------------------------------------- drawings
def foam(c, x0, x1, y, top, seed=1, r=(0.10, 0.26), colour=FOAM, n=None, layer=FILL):
    """A heap of bubbles on the line y between x0 and x1. top(x) is its height."""
    rnd = random.Random(seed)
    n = n or round(34 * (x1 - x0))
    spots = []
    for _ in range(n):
        x = rnd.uniform(x0, x1)
        spots.append((x, y + rnd.random() ** 0.8 * top(x), rnd.uniform(*r)))
    for x, yy, q in sorted(spots, key=lambda p: -p[1]):
        c.circle((x, yy), q, fill="white", color=colour, width=0.7, layer=layer)


def water(c, x0, x1, y0, y1, colour=WATER, waves=True, layer=FILL):
    """Water between two heights, with a line of small waves on it."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, 0.82), color=None, layer=layer)
    if waves:
        n = max(round((x1 - x0) / 0.05), 8)
        c.path([(x0 + (x1 - x0) * i / n, y1 + 0.04 * math.sin(2 * math.pi * (x1 - x0) * i / n / 0.6)) for i in range(n + 1)], color=colour, width=1.0)


def mud(c, x0, x1, y0, y1, seed=2, layer=FILL):
    """Mud on the ground, with dots."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(MUD, 0.65), color=MUD, width=0.7, layer=layer)
    rnd = random.Random(seed)
    for _ in range(round(26 * (x1 - x0) * (y1 - y0))):
        c.circle((rnd.uniform(x0 + 0.06, x1 - 0.06), rnd.uniform(y0 + 0.06, y1 - 0.06)), 0.025, fill=MUD, color=None, layer=MARK)


def clock(c, x, y, r, part, colour=GREY):
    """A clock whose hand has gone through `part` of a round, with this part shaded."""
    c.circle((x, y), r, fill="white", color=colour, width=1.3, layer=FILL)
    n = max(round(40 * part), 2)
    c.polygon([(x, y), *[(x + 0.86 * r * math.sin(2 * math.pi * part * i / n), y + 0.86 * r * math.cos(2 * math.pi * part * i / n)) for i in range(n + 1)]], fill=tint(colour, 0.6), color=None, layer=FILL)
    for k in range(12):
        a = math.pi * k / 6
        c.segment((x + 0.88 * r * math.sin(a), y + 0.88 * r * math.cos(a)), (x + r * math.sin(a), y + r * math.cos(a)), color=colour, width=0.7)
    a = 2 * math.pi * part
    c.segment((x, y), (x, y + 0.8 * r), color=colour, width=0.8)
    c.segment((x, y), (x + 0.8 * r * math.sin(a), y + 0.8 * r * math.cos(a)), color="ink", width=1.6)


def jar(c, x, y, w, h, level, colour=GREY, lid=True):
    """A glass jar that stands on (x, y), with water up to the share `level` of its height."""
    water(c, x - w / 2 + 0.05, x + w / 2 - 0.05, y + 0.04, y + level * h)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=colour, width=1.4)
    if lid:
        c.polygon([(x - w / 2 - 0.08, y + h), (x + w / 2 + 0.08, y + h), (x + w / 2 + 0.08, y + h + 0.22), (x - w / 2 - 0.08, y + h + 0.22)], fill=tint(colour, 0.5), color=colour, width=0.9, layer=FILL)


def spot(c, x, y, ink=RIGHT, r=0.24):
    """A coloured spot under a place in a molecule."""
    c.circle((x, y), r, fill=tint(ink, 0.65), color=None, layer=FILL)


__all__ = ["COUNTS", "FOAM", "MOLS", "MUD", "OXYGEN_OF_SOAP", "YEAR", "clock", "foam", "four_counts", "half_at", "head", "jar", "left", "math", "mol", "molar", "mud", "random", "rule", "spot",
           "store", "table", "tail", "test_curve", "water"]
