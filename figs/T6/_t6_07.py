"""Shared by the figures of T6, Chapter 7: the curves of the ideal vessels, one invented pulse, the salt tests of Sheffield and the cups.

Everything is computed here, and `same` compares each printed number. Times are in units of the space time where nothing else is said.
"""

import csv
import math
from pathlib import Path

from _t6 import BACK, FILL, GREY, MAIN, MARK, root, simpson, tint, words

from chb.figlib import FULL, figure  # noqa: F401  the figures take both from here

WATER, DYE = "#3B82B5", "#6D28D9"
DATA = Path(__file__).resolve().parents[2] / "data/T6/sheffield-tracer/extract"


def same(a, b, digits):
    assert round(a, digits) == b, (a, b)


# ------------------------------------------------------------------------------------------ N equal tanks, and the layered flow
def tanks_e(n, x):
    """E of n equal tanks in a row, in units of 1/tau, at the time x tau."""
    if x <= 0:
        return 1.0 if n == 1 else 0.0
    return math.exp(n * math.log(n) + (n - 1) * math.log(x) - n * x - math.lgamma(n))


def tanks_f(n, x):
    """The share that has left n equal tanks after the time x tau."""
    term = total = math.exp(-n * x)
    for i in range(1, n):
        term *= n * x / i
        total += term
    return 1 - total


def layer_e(x):
    return 0.0 if x < 0.5 else 0.5 / x ** 3


def layer_f(x):
    return 0.0 if x < 0.5 else 1 - 0.25 / x ** 2


def leaves(n, share):
    """The time at which this share has left n tanks."""
    return root(lambda x: tanks_f(n, x) - share, 0, 8)


for _n, _w in ((1, (0.393, 0.632, 0.865, 0.950)), (2, (0.264, 0.594, 0.908, 0.983)), (3, (0.191, 0.577, 0.938, 0.994)), (5, (0.109, 0.560, 0.971, 0.999)), (10, (0.032, 0.542, 0.995, 1.0))):
    for _x, _v in zip((0.5, 1, 2, 3), _w, strict=True):
        same(tanks_f(_n, _x), _v, 3)
for _n, _v in ((1, 0.105), (2, 0.266), (3, 0.367), (4, 0.436), (5, 0.487), (6, 0.525), (10, 0.622), (20, 0.726)):
    same(leaves(_n, 0.1), _v, 3)
for _x, _v in ((1, 0.75), (2, 0.9375), (0.527, 0.100), (0.707, 0.500)):
    same(layer_f(_x), _v, 3 if _x < 1 else 6)
same(simpson(lambda x: tanks_e(5, x), 0, 6), 1, 4)


# ------------------------------------------------------------------------------------------ a record that is cut off, stirred tank
def cut(x):
    """The share of the pulse that a record of the length x tau has seen, and the mean that it gives."""
    seen = 1 - math.exp(-x)
    return seen, (1 - x * math.exp(-x) / seen)


for _x, _s, _m in ((1, 0.632, 0.418), (2, 0.865, 0.687), (3, 0.950, 0.843), (5, 0.993, 0.966)):
    same(cut(_x)[0], _s, 3)
    same(cut(_x)[1], _m, 3)


# ------------------------------------------------------------------------------------------ the invented pulse of sections 2 and 3
TIME = list(range(10))                                                        # min
SALT = [0, 6, 10, 8, 6, 4, 3, 2, 1, 0]                                        # g/L
AREA = float(sum(SALT))                                                       # g min/L: with zero at both ends the trapezes give the plain sum
E_PULSE = [c / AREA for c in SALT]
F_PULSE = [sum((E_PULSE[i] + E_PULSE[i + 1]) / 2 for i in range(k)) for k in range(10)]
MEAN = sum(t * c for t, c in zip(TIME, SALT, strict=True)) / AREA
SQUARE = sum(t * t * c for t, c in zip(TIME, SALT, strict=True)) / AREA
WIDTH = math.sqrt(SQUARE - MEAN ** 2)
assert (AREA, max(E_PULSE)) == (40, 0.25)
same(MEAN, 3.35, 9)
same(SQUARE, 14.6, 9)
same(WIDTH ** 2, 3.38, 2)
same(WIDTH, 1.84, 2)
same((WIDTH / MEAN) ** 2, 0.30, 2)
same((MEAN / WIDTH) ** 2, 3.3, 1)
for _k, _v in enumerate((0, 0.075, 0.275, 0.5, 0.675, 0.8, 0.8875, 0.95, 0.9875, 1)):
    same(F_PULSE[_k], _v, 9)


# ------------------------------------------------------------------------------------------ a short cut and a dead part
def faulty(x, short, dead):
    """The share that has left a tank in which `short` of the stream goes straight to the outlet and `dead` of the volume stands still."""
    return short + (1 - short) * (1 - math.exp(-x * (1 - short) / (1 - dead)))


same(faulty(0.5, 0.2, 0.0), 0.464, 3)
same(faulty(1, 0, 0.25), 0.736, 3)
same(60 * 0.75 / 0.8, 56.25, 9)


# ------------------------------------------------------------------------------------------ the salt tests
def read(name):
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


SLOPE, PRINTED = 0.00058407, 0.7673                                           # g/mL for one mS/cm, and the reading that the authors call clear water
READINGS = {}
for _r in read("readings"):
    READINGS.setdefault(_r["test"], []).append((float(_r["seconds"]), float(_r["mS_per_cm"])))
TESTS = {r["test"]: (float(r["water_mL"]), float(r["flow_L_per_min"])) for r in read("tests")}


def record(test, zero=None, points=None):
    """Found, space time, mean and spread of a test. zero is the reading of clear water; None takes the one of the authors."""
    p = points or READINGS[test]
    zero = PRINTED if zero is None else zero
    volume, flow = TESTS[test]
    c = [(t, max(0.0, SLOPE * (x - zero))) for t, x in p]
    trapeze = lambda f: sum((f(*u) + f(*v)) / 2 * (v[0] - u[0]) for u, v in zip(c, c[1:]))  # noqa: E731
    area = trapeze(lambda t, y: y)
    mean = trapeze(lambda t, y: t * y) / area
    spread = trapeze(lambda t, y: t * t * y) / area - mean ** 2
    return {"found": area * flow * 1000 / 60 / 6.5, "tau": volume / (flow * 1000 / 60), "mean": mean, "sigma": math.sqrt(spread), "n": mean ** 2 / spread}


for _t, _f, _m, _r, _n in (("1.1", 0.36, 87, 0.33, 0.9), ("1.3", 0.44, 40, 0.82, 4.1), ("1.4", 0.38, 73, 0.75, 2.9), ("2.1", 0.60, 77, 0.80, 1.8), ("3.1", 0.68, 184, 0.63, 1.6)):
    _d = record(_t)
    same(_d["found"], _f, 2)
    same(_d["mean"], _m, 0)
    assert abs(_d["mean"] / _d["tau"] - _r) < 0.0062, (_t, _d["mean"] / _d["tau"])
    same(_d["n"], _n, 1)


# ------------------------------------------------------------------------------------------ the cups
ONE = [0.8 ** n for n in range(13)]
THREE = [(1.0, 0.0, 0.0)]
for _ in range(60):
    _a, _b, _c = THREE[-1]
    THREE.append((_a * 2 / 3, _b * 2 / 3 + _a / 3, _c * 2 / 3 + _b / 3))
same(ONE[10], 0.107, 3)
for _k, _v in ((3, 0.222), (5, 0.329), (6, 0.329), (10, 0.195), (18, 0.026)):
    same(THREE[_k][2], _v, 3)


# ------------------------------------------------------------------------------------------ things
def fmt(x, digits=2):
    return f"{x:.{digits}f}"


def clock(c, x, y, r=0.45, turn=0.25, colour=GREY, fill="#ffffff"):
    """A clock without numbers. The hand has made `turn` of a round, and the time that has passed is shaded."""
    c.circle((x, y), r, color=colour, width=1.4, fill=fill)
    if turn > 0:
        full = min(turn, 0.999)
        pts = [(x, y)] + [(x + 0.86 * r * math.sin(2 * math.pi * full * i / 30), y + 0.86 * r * math.cos(2 * math.pi * full * i / 30)) for i in range(31)]
        c.path(pts, closed=True, color=None, width=0, fill=tint(colour, 0.65))
    for k in range(12):
        a = math.pi * k / 6
        c.segment((x + 0.84 * r * math.sin(a), y + 0.84 * r * math.cos(a)), (x + 0.96 * r * math.sin(a), y + 0.96 * r * math.cos(a)), color=colour, width=0.7)
    a = 2 * math.pi * turn
    c.segment((x, y), (x + 0.75 * r * math.sin(a), y + 0.75 * r * math.cos(a)), color="ink", width=1.6)


def cup(c, x, y, w=1.3, h=1.7, level=0.6, colour=0.5, edge=GREY, word=None):
    """A clear cup, a little wider at the top, with coloured water. colour is the share of the colour of the first cup, None for clear water."""
    b = 0.8 * w
    wl = b + (w - b) * level
    fill = tint(WATER, 0.88) if colour is None else tint(DYE, 0.95 - 0.62 * colour ** 0.75)
    c.path([(x - b / 2, y), (x + b / 2, y), (x + wl / 2, y + level * h), (x - wl / 2, y + level * h)], closed=True, color=None, width=0, fill=fill, layer=BACK)
    c.path([(x - w / 2, y + h), (x - b / 2, y), (x + b / 2, y), (x + w / 2, y + h)], color=edge, width=1.6)
    c.segment((x - wl / 2, y + level * h), (x + wl / 2, y + level * h), color=edge, width=0.8)
    if word:
        words(c, x, y + 0.45 * level * h, word)


__all__ = ["AREA", "BACK", "DYE", "E_PULSE", "FILL", "FULL", "F_PULSE", "GREY", "MAIN", "MARK", "MEAN", "ONE", "PRINTED", "READINGS", "SALT", "SQUARE", "TESTS", "THREE", "TIME", "WATER", "WIDTH", "clock", "cup", "cut", "faulty", "figure", "fmt", "layer_e", "layer_f", "leaves", "read", "record", "root", "same", "tanks_e", "tanks_f", "tint", "words"]
