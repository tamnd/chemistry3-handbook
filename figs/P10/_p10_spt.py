"""Shared by the figures of Chapter 11 of P10: the yields of data/P10/split-yields, the seven pieces of the relay race, the outline of a drop that gets
long and parts, and the places of its particles.

The shape of the drop is a drawing and no computation: the line on which the fields of two balls add up to one, scaled to the same area in each step.
"""

import csv
import math
import os

import numpy as np
from _p10_nls import NEUTRON, PROTON
from chb.figlib import MARK

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "P10", "split-yields", "extract")


def _read(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


BY_MASS = {int(r["mass_number"]): float(r["atoms_from_100_splits"]) for r in _read("mass-numbers.csv")}
BY_ELEMENT = {int(r["z"]): (r["symbol"], float(r["atoms_from_100_splits"])) for r in _read("elements.csv")}
BORN = {}
WITH_MOTHERS = {}
for _r in _read("yields.csv"):
    _k = (int(_r["z"]), int(_r["mass_number"]))
    BORN[_k] = BORN.get(_k, 0.0) + 100 * float(_r["born_from_one_split"])
    if _r["level"] == "0" and _r["with_all_mothers"]:
        WITH_MOTHERS[_k] = 100 * float(_r["with_all_mothers"])
assert round(sum(BY_MASS.values())) == 200 and round(BY_MASS[95], 2) == 6.55 and round(BY_MASS[117], 3) == 0.012

HOUR, DAY, YEAR = 3600.0, 86400.0, 365.25 * 86400
# the seven pieces of the table in Section 5: symbol, protons, mass number, half-life in seconds, yield for one split with all mothers
SEVEN = tuple((s, z, m, half, WITH_MOTHERS[(z, m)] / 100) for s, z, m, half in (
    ("Mo", 42, 99, 65.924 * HOUR), ("I", 53, 131, 8.0252 * DAY), ("Ba", 56, 140, 12.751 * DAY), ("Zr", 40, 95, 64.032 * DAY),
    ("Ce", 58, 144, 284.91 * DAY), ("Cs", 55, 137, 30.08 * YEAR), ("Sr", 38, 90, 28.91 * YEAR)))
assert [round(s[4], 4) for s in SEVEN] == [0.0613, 0.0288, 0.0631, 0.065, 0.0547, 0.0622, 0.0573]
RACE = {"Mo": "#7C3AED", "I": "#BE123C", "Ba": "#1D4ED8", "Zr": "#0F766E", "Ce": "#6B7280", "Cs": "#C2410C", "Sr": "#A16207"}


def activity(k, t):
    """The activity in Bq of the piece k of SEVEN at the time t in seconds, for a million million splits at time zero."""
    _, _, _, half, y = SEVEN[k]
    lam = math.log(2) / half
    return 1e12 * y * lam * np.exp(-lam * np.asarray(t, float))




assert [round(float(activity(0, DAY)), -3), round(float(activity(2, 30 * DAY)), -1), round(float(activity(5, 100 * YEAR)), 1)] == [139000, 7780, 4.5]


def field(x, y, a, r1, r2):
    """Two balls with the radii r1 (at -a) and r2 (at +a): the line field = 1 is the skin."""
    return r1**2 / ((x + a) ** 2 + y**2 + 1e-9) + r2**2 / ((x - a) ** 2 + y**2 + 1e-9)


def outline(a, r1=1.0, r2=0.786, n=160):
    """The skin of the drop for the half distance a, as lists of points: one list as long as it holds together and two after that. The whole area is pi."""
    xs = np.linspace(-a - 2 * r1, a + 2 * r2, 6001)

    def height(x):
        if field(x, 0.0, a, r1, r2) < 1:
            return 0.0
        lo, hi = 0.0, 4.0
        # the field falls on the way outward from the axis
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if field(x, mid, a, r1, r2) >= 1 else (lo, mid)
        return lo

    inside = field(xs, 0.0, a, r1, r2) >= 1
    parts, start = [], None
    for i, q in enumerate(inside):
        if q and start is None:
            start = i
        if not q and start is not None:
            parts.append((xs[start], xs[i - 1]))
            start = None
    out, area = [], 0.0
    for u, v in parts:
        t = (u + v) / 2 - (v - u) / 2 * np.cos(np.linspace(0, math.pi, n))
        h = np.array([height(x) for x in t])
        area += 2 * float(((h[1:] + h[:-1]) / 2 * np.diff(t)).sum())
        out.append(np.concatenate([np.stack([t, h], 1), np.stack([t[::-1], -h[::-1]], 1)]))
    k = math.sqrt(math.pi / area)
    return [k * p for p in out], k


def places(a, n=236, z=92, r1=1.0, r2=0.786):
    """The places of n balls that fill the drop with the half distance a, and which z of them are protons. Lengths as in outline()."""
    _, k = outline(a, r1, r2)
    s = math.sqrt(2 * math.pi / math.sqrt(3) / (1.13 * n))
    pts = [(s * (i + 0.5 * (j % 2)) + 0.013, s * j * math.sqrt(3) / 2 + 0.017) for i in range(-60, 61) for j in range(-40, 41)]
    pts.sort(key=lambda p: -float(field(p[0] / k, p[1] / k, a, r1, r2)))
    pts = sorted(pts[:n])
    return pts, protons(pts, z), s


def protons(pts, z):
    """z of the points, spread evenly: one after the other the point that lies furthest from those that have a charge."""
    p = np.array(pts)
    near = np.hypot(*(p - p.mean(axis=0)).T) * 0.05
    has = np.zeros(len(p), bool)
    push = near.copy()
    for _ in range(z):
        i = int(np.argmin(np.where(has, np.inf, push)))
        has[i] = True
        push = push + 1.0 / (np.hypot(*(p - p[i]).T) + 0.02) ** 3 * 1e-3
    return has


def swarm(c, x, y, scale, pts, has, r):
    """Small balls without signs: protons orange, neutrons pale."""
    for (u, v), p in zip(pts, has, strict=True):
        c.circle((x + scale * u, y + scale * v), r, color="#475569", fill=PROTON if p else NEUTRON, width=0.35, layer=MARK)


__all__ = ["BORN", "BY_ELEMENT", "BY_MASS", "DAY", "HOUR", "RACE", "SEVEN", "WITH_MOTHERS", "YEAR", "activity", "field", "outline", "places", "protons", "swarm"]
