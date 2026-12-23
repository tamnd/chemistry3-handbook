"""Shared by the figures of P4, Chapter 6: the chain with a hidden substance, its exact course, the map of fairness, small signs.

The constants are invented, except those of N2O5, which come from atkinson2004 and daniels1921. The numbers of the text of the
chapter are checked here and in the programs with an `assert`.
"""

import math

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint

from chb.figlib import FILL, FULL, WIDE
from chb.figlib import BACK as UNDER
from chb.figlib import particles as pt
from chb.figlib import physics as pl

WATER, CRUST, WOOD = "#2F6DB5", "#B7793A", "#8A6A4A"
lg = math.log10


def course(k1, km, k2, t):
    """A, B and C at the time t for A <=> B, B -> C, with A = 1 at the start: the exact solution."""
    s = k1 + km + k2
    d = math.sqrt(s * s - 4 * k1 * k2)
    fast, slow = (s + d) / 2, 2 * k1 * k2 / (s + d)
    b = k1 / (fast - slow) * (math.exp(-slow * t) - math.exp(-fast * t)) if fast - slow > 1e-9 else k1 * t * math.exp(-slow * t)
    # dA/dt = -k1 A + km B with the same two exponents
    a = ((k1 - slow) * math.exp(-fast * t) + (fast - k1) * math.exp(-slow * t)) / (fast - slow) if fast - slow > 1e-9 else 1 - b
    return a, b, 1 - a - b


def exact(k1, km, k2):
    """The constant with which A and B fade together, late in the run."""
    s = k1 + km + k2
    return 2 * k1 * k2 / (s + math.sqrt(s * s - 4 * k1 * k2))


def steady(k1, km, k2):
    return k1 * k2 / (km + k2)


def short(k1, km, k2):
    return k1 * k2 / km


THREE = ((1, 1000, 10), (1, 0.01, 10), (1, 10, 10))
assert [round(steady(*m), 4) for m in THREE] == [0.0099, 0.9990, 0.5]
assert [round(exact(*m), 5) for m in THREE] == [0.00989, 0.99889, 0.48751] and [round(short(*m), 2) for m in THREE] == [0.01, 1000, 1]
NINE = ((0.2, 40, 1), (1, 1, 50), (0.5, 10, 10), (10, 90, 3), (4, 0.5, 40), (8, 8, 8), (30, 100, 2), (6, 0.6, 6), (0.05, 2, 3))
GOOD = [steady(*m) / exact(*m) < 1.05 for m in NINE]
SHORT = [short(*m) / exact(*m) < 1.05 for m in NINE]
assert GOOD == [True, True, True, False, True, False, False, False, True] and SHORT == [True] + 8 * [False]
assert all(short(*m) > steady(*m) > exact(*m) for m in NINE)
assert [round(100 * (steady(*m) / exact(*m) - 1), 1) for m in NINE] == [0.5, 0.0, 1.3, 10.4, 0.1, 30.9, 29.0, 24.6, 0.4]
assert [round(m[0] / (m[1] + m[2]), 3) for m in NINE] == [0.005, 0.02, 0.025, 0.108, 0.099, 0.5, 0.294, 0.909, 0.01]

# ------------------------------------------------------------------------------- the most of B in the chain
top = lambda r: r ** (-r / (r - 1))                    # noqa: E731
when = lambda r: math.log(r) / (r - 1)                 # noqa: E731
assert [round(100 * top(r), 2) for r in (2, 5, 10, 50, 100)] == [25, 13.37, 7.74, 1.85, 0.95]
assert [round(when(r), 3) for r in (2, 5, 10, 50, 100)] == [0.693, 0.402, 0.256, 0.08, 0.047]
assert abs(course(1, 0, 10, when(10))[1] - top(10)) < 1e-9

# ------------------------------------------------------------------------------- N2O5 at 25 °C and 1 bar
OPEN, CLOSE, WHOLE = 0.044, 7.5e8, 3.38e-5             # 1/s, L/(mol s), 1/s
STAY = 1 / (CLOSE * 1e-3)                              # s, with 1 mmol/L of NO2
assert round(OPEN / WHOLE, -2) == 1300 and round(STAY * 1e6, 1) == 1.3 and round(1 / OPEN) == 23
assert round(1 / WHOLE / 3600, 1) == 8.2
HUNGER = 2.6e-11 / 1.24e-12
assert round(HUNGER) == 21
assert [round(21 * x / (1 + 21 * x), 3) for x in (0.01, 0.1, 1, 10)] == [0.174, 0.677, 0.955, 0.995]

SHAPES = {
    "N2O5": [("O", 0.0, 0.22), ("N", -1.0, -0.12), ("N", 1.0, -0.12), ("O", -1.72, 0.45), ("O", -1.42, -1.0), ("O", 1.72, 0.45),
             ("O", 1.42, -1.0)],
    "NO3": [("N", 0.0, 0.0), ("O", 0.0, 0.95), ("O", -0.85, -0.5), ("O", 0.85, -0.5)],
    "NO2": [("N", 0.0, 0.25), ("O", -0.85, -0.3), ("O", 0.85, -0.3)],
    "NO": [("N", -0.45, 0.0), ("O", 0.45, 0.0)],
    "O2": [("O", -0.48, 0.0), ("O", 0.48, 0.0)],
    "N2O2": [("N", -0.45, 0.25), ("N", 0.45, 0.25), ("O", -1.2, -0.25), ("O", 1.2, -0.25)],
}


def mol(c, p, species, r=0.24, turn=0):
    pt.molecule(c, p, species, r=r, turn=turn, shapes=SHAPES)


# ------------------------------------------------------------------------------- the map of fairness
def edge_steady(x):
    """The largest k1/(k-1 + k2) for which the steady state gives the constant to 5 percent, at x = k-1/k2."""
    return 0.0525 / (1.05 - 1 / (1 + x))


def edge_short(x):
    """The same for the short way K k2; it exists for x above 20 only."""
    z = 1.05 * x / (1 + x)
    return max(0.0, (z * z - z) / (z - 1 / (1 + x)))


for _x in (0.1, 1, 50):                                # test of the two edges with the exact constant
    _m = (edge_steady(_x) * (1 + _x), _x, 1)
    assert abs(steady(*_m) / exact(*_m) - 1.05) < 1e-6
_m = (edge_short(50) * 51, 50, 1)
assert abs(short(*_m) / exact(*_m) - 1.05) < 1e-6
assert edge_short(19.9) == 0 and round(edge_steady(1e6), 3) == 0.05


def fairness(c, box, names=True):
    """The map: x = k-1/k2 from 0.001 to 1000, y = k1/(k-1 + k2) from 0.0001 to 1, both logarithmic."""
    f = pl.Frame(c, (-3, 3), (-4, 0), box=box)
    us = np.linspace(-3, 3, 181)
    c.path([f(-3, -4), *[f(u, min(0, lg(edge_steady(10 ** u)))) for u in us], f(3, -4)], closed=True, color=None,
           fill=tint(FORWARD, 0.85), layer=UNDER)
    ws = [u for u in np.linspace(lg(20.05), 3, 161) if edge_short(10 ** u) > 1e-4]
    c.path([f(ws[0], -4), *[f(u, lg(edge_short(10 ** u))) for u in ws], f(3, -4)], closed=True, color=None, fill=tint(FORWARD, 0.55),
           layer=UNDER)
    f.axes("k_{-1}/k_2", "k_1/(k_{-1}+k_2)", "", "", xticks=range(-3, 4), xticklabels=["0.001", "0.01", "0.1", "1", "10", "100", "1000"],
           yticks=range(-4, 1), yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], over=0.3, grid=False)
    c.path([f(u, min(0, lg(edge_steady(10 ** u)))) for u in us], color=FORWARD, width=1.3)
    c.path([f(ws[0], -4), *[f(u, lg(edge_short(10 ** u))) for u in ws]], color=FORWARD, width=1.0, dash="dashed")
    return f


# ------------------------------------------------------------------------------- hills
def hills(c, box, levels, yr, xs=None, color="ink", yticks=(), axis=True, half=0.3, width=1.4):
    """An energy profile through the levels (kJ/mol) in a box of the page. Gives the map from (place, energy) to the page."""
    n = len(levels)
    xs = list(range(n)) if xs is None else xs
    f = pl.Frame(c, (-0.6, n - 0.4), yr, box=box)
    if axis:
        f.axes("", "E", "", "kJ/mol", xticks=(), yticks=yticks, over=0.25)
        c.text(((box[0] + box[2]) / 2, box[1]), "progress of the reaction", pos="below", gap=3, color="muted")
    pts = [f(xs[0] - half, levels[0])]
    for i in range(n - 1):
        a, b = xs[i] + (half if i == 0 else 0), xs[i + 1] - (half if i == n - 2 else 0)
        for u in np.linspace(0, 1, 41):
            pts.append(f(a + u * (b - a), levels[i] + (levels[i + 1] - levels[i]) * (1 - math.cos(math.pi * u)) / 2))
    pts.append(f(xs[-1] + half, levels[-1]))
    c.path(pts, color=color, width=width)
    return f


RT = 2.479                                             # kJ/mol at 25 °C


def control2(levels):
    """The control of the second step in a profile A, pass, valley, pass, C with equal frequency factors."""
    q = math.exp((levels[3] - levels[1]) / RT)         # k-1/k2
    return q / (1 + q)


assert round(control2((0, 80, 60, 90, 20)), 2) == 0.98 and round(math.exp(10 / RT)) == 56


# ------------------------------------------------------------------------------- signs
def loaf(c, x, y, s=0.5):
    """A small round loaf with three cuts; (x, y) is the middle of its foot."""
    a = np.radians(np.linspace(0, 180, 40))
    c.path([(x + s * math.cos(u), y + 0.72 * s * math.sin(u)) for u in a], closed=True, width=0.9, color="#6B4423", fill=tint(CRUST, 0.35))
    for d in (-0.42, 0, 0.42):
        c.segment((x + s * (d - 0.09), y + 0.24 * s), (x + s * (d + 0.09), y + 0.52 * s), color="#6B4423", width=0.8)


def sign(c, p, kind, r=0.17):
    """One molecule as a sign: A a disc, B a diamond, C a square."""
    x, y = p
    if kind == "A":
        c.circle((x, y), r, n=36, color=USED, width=0.7, fill=USED)
    elif kind == "B":
        q = 1.25 * r
        c.path([(x + q, y), (x, y + q), (x - q, y), (x, y - q)], closed=True, color=HIDDEN, width=0.7, fill=HIDDEN)
    else:
        q = 0.88 * r
        c.path([(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)], closed=True, color=FORMED, width=0.7, fill=FORMED)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def lines(c, x, y, *words, step=0.42, pos="right", gap=0, **kw):
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.8):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


def back_and_forth(c, x0, x1, y, w=0.9, d=0.09, tip=0.2):
    """The two half arrows of a step that goes both ways."""
    for s in (1, -1):
        a, b = (x0, y + d * s), (x1, y + d * s)
        c.segment(a, b, width=w)
        e = b if s == 1 else a
        c.segment(e, (e[0] - tip * s, e[1] + 0.13 * s), width=w)


__all__ = ["BACK", "CLOSE", "CRUST", "FILL", "FORMED", "FORWARD", "FULL", "GOOD", "GREY", "HIDDEN", "NINE", "OPEN", "RT", "SHORT", "STAY",
           "THREE", "UNDER", "USED", "WATER", "WHOLE", "WIDE", "WOOD", "back_and_forth", "card", "control2", "course", "edge_short",
           "edge_steady", "exact", "fairness", "frame", "hills", "lg", "lines", "loaf", "math", "mol", "np", "page", "pl", "short", "sign",
           "steady", "tint", "top", "when"]
