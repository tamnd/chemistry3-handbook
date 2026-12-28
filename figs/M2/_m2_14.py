"""Shared by the figures of M2, Chapter 14: quartz from its records, the net of squares that lean, plates, and a crack.

Blue is always the cold form of a solid and orange the hot form. The places of the atoms of quartz are those of the data set quartz-cells
(entries 9005017 to 9005033 of the Crystallography Open Database). Between two records the places are put on a straight line.

    quartz(298)                                   edges and places of quartz at 298 K
    net = tetrahedra(quartz(298), reach=9)        the tetrahedra around the middle, seen along the main axis: (height, [four corners])
    slabs(c, net, at=(3, 3), k=0.3)               draws them, 0.3 cm for one angstrom
    lean(c, 1.0, 1.0, 4, 3, 0.7, 12)              4 x 3 squares linked at their corners, turned by 12 degrees left and right in turn
"""

import csv
import importlib.util
import math
import os

import numpy as np
from _m2_bands import (
    ATOM,
    BACK,
    BOND,
    FILL,
    FULL,
    MAIN,
    MARK,
    SECOND,
    card,
    figure,
    note,
    page,
    pl,
    say,
    tint,
)

COLD, HOT, BAD, GOOD, PALE = "#1D4ED8", "#B45309", "#BE123C", "#0F6868", "#6B7280"
OXYGEN, SILICON = "#BE123C", "#4B5563"
CLAY = "#C98B5E"
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "..", "..", "data", "M2", "quartz-cells")
_spec = importlib.util.spec_from_file_location("quartz_cells", os.path.join(FOLDER, "fetch.py"))
data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(data)
FLIP = 846.0                                                             # K, where the two forms change into each other: 573 degrees Celsius
KEYS = ("a", "c", "si_x", "o_x", "o_y", "o_z")


def records():
    """The seventeen records as numbers, with the volume of the cell in cubic angstrom."""
    out = []
    for r in data.rows():
        one = {k: float(r[k]) for k in KEYS} | {"kelvin": float(r["kelvin"]), "hot": r["group"] == "P 62 2 2"}
        one["volume"] = one["a"] ** 2 * one["c"] * math.sqrt(3) / 2
        out.append(one)
    return out


def quartz(kelvin):
    """Edges and places at any temperature between the first and the last record. Next to the change the nearest two records of the same form count."""
    all_ = [r for r in records() if r["hot"] == (kelvin > FLIP)]
    t = [r["kelvin"] for r in all_]
    i = min(max(int(np.searchsorted(t, kelvin)), 1), len(t) - 1)
    s = (kelvin - t[i - 1]) / (t[i] - t[i - 1])
    if kelvin > FLIP and kelvin < t[0]:
        s = 0.0
    return {k: all_[i - 1][k] + s * (all_[i][k] - all_[i - 1][k]) for k in KEYS}


def tetrahedra(q, reach=9.0, middle=(0.0, 0.0)):
    """The tetrahedra with their silicon within reach (angstrom) of the middle, seen along the main axis: (step of the stair 0, 1 or 2, silicon, corners)."""
    a, o, si, out = q["a"], (q["o_x"], q["o_y"], q["o_z"]), (q["si_x"], 0.0, 0.0), []
    moves = data.MOVES["P 32 2 1"]
    n = int(reach / a) + 3

    def flat(p):
        return np.array([a * (p[0] - p[1] / 2), a * p[1] * math.sqrt(3) / 2, q["c"] * p[2]])

    def all_of(place):
        got = []
        for m in moves:
            p = [data.term(part, place) for part in m.split(",")]
            p = [p[0] % 1, p[1] % 1, p[2] % 1]
            for i in range(-n, n + 1):
                for j in range(-n, n + 1):
                    for k in (-1, 0, 1):
                        x = flat((p[0] + i, p[1] + j, p[2] + k))
                        if all(abs(x - y).max() > 1e-3 for y in got[-1:]):
                            got.append(x)
        return np.array(got)

    oxygen, seen = all_of(o), set()
    for s in all_of(si):
        if math.hypot(s[0] - middle[0], s[1] - middle[1]) > reach or not -0.01 < s[2] < q["c"] - 0.01:
            continue
        key = tuple(round(float(v), 2) for v in s)
        if key in seen:
            continue
        seen.add(key)
        near = oxygen[np.linalg.norm(oxygen - s, axis=1) < 2.0]
        near = np.unique(near.round(3), axis=0)
        assert len(near) == 4, (key, len(near))
        out.append((round(3 * s[2] / q["c"]) % 3, s, near))
    return out


STEPS = (0.78, 0.5, 0.2)                                                 # how pale the three steps of the stair are


def slabs(c, net, at, k, ink=COLD, middle=(0.0, 0.0), dots=True, width=0.7):
    """The tetrahedra seen along the main axis, the lowest step first. The two upper corners are joined by a full line."""
    for step, _, near in sorted(net, key=lambda r: r[0]):
        flat = [(at[0] + k * (p[0] - middle[0]), at[1] + k * (p[1] - middle[1])) for p in near]
        m = (sum(p[0] for p in flat) / 4, sum(p[1] for p in flat) / 4)
        ring = sorted(flat, key=lambda p: math.atan2(p[1] - m[1], p[0] - m[0]))
        c.polygon(ring, color="ink", width=width, fill=tint(ink, STEPS[step]), layer=MAIN)
    if dots:
        for _, _, near in net:
            for p in near:
                c.circle((at[0] + k * (p[0] - middle[0]), at[1] + k * (p[1] - middle[1])), 0.05, color=None, fill=OXYGEN, layer=MARK)


def square(x, y, side, angle):
    t = math.radians(angle)
    out = []
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        out.append((x + side * (dx * math.cos(t) - dy * math.sin(t)) / math.sqrt(2), y + side * (dx * math.sin(t) + dy * math.cos(t)) / math.sqrt(2)))
    return out


def lean(c, x, y, cols, rows, side, angle, ink=COLD, first=1, other=None, border=None):
    """Squares linked at their corners. Neighbours turn in opposite directions, so the net shrinks as one piece. (x, y) is the middle of the square at the lower
    left. first says which way that square turns. With a border b, the squares from the column b on have the other sense and the colour other. Gives the step."""
    step = side * math.sqrt(2) * math.cos(math.radians(angle))
    for i in range(cols):
        for j in range(rows):
            sense = first * (1 if (i + j) % 2 == 0 else -1)
            hue = ink
            if border is not None and i == border:
                sense = 0
                hue = PALE
            elif border is not None and i > border:
                sense, hue = -sense, other or ink
            c.polygon(square(x + i * step, y + j * step, side, sense * angle), color="ink", width=0.8, fill=tint(hue, 0.55 if (i + j) % 2 == 0 else 0.75), layer=MAIN)
    return step


def crack(c, points, wide=0.06, ink="#1F2328"):
    """A crack along the points, widest in the middle of its way."""
    n = len(points)
    left = [(x, y + wide * math.sin(math.pi * i / (n - 1))) for i, (x, y) in enumerate(points)]
    right = [(x, y - wide * math.sin(math.pi * i / (n - 1))) for i, (x, y) in enumerate(points)]
    c.polygon(left + right[::-1], color=ink, width=0.8, fill=ink, layer=MARK)


def arrow(c, p, q, ink="ink", width=1.2, both=False):
    c.path([p, q], color=ink, width=width, arrow="<->" if both else "->", layer=MARK)


def cross(c, x, y, r=0.16, ink=BAD, width=1.9):
    c.segment((x - r, y - r), (x + r, y + r), color=ink, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=ink, width=width, layer=MARK)


def hook(c, x, y, r=0.17, ink=GOOD, width=1.9):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=ink, width=width, layer=MARK)


def table(name, file):
    with open(os.path.join(HERE, "..", "..", "data", name, "extract", file), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


__all__ = [
    "ATOM",
    "BACK",
    "BAD",
    "BOND",
    "CLAY",
    "COLD",
    "FILL",
    "FLIP",
    "FULL",
    "GOOD",
    "HOT",
    "MAIN",
    "MARK",
    "OXYGEN",
    "PALE",
    "SECOND",
    "SILICON",
    "arrow",
    "card",
    "crack",
    "cross",
    "data",
    "figure",
    "hook",
    "lean",
    "math",
    "note",
    "np",
    "page",
    "pl",
    "quartz",
    "records",
    "say",
    "slabs",
    "square",
    "table",
    "tetrahedra",
    "tint",
]  # fmt: skip
