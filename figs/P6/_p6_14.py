"""Shared by the figures of P6, Chapter 14: the count for balls by both roads, the nine constants of 1899 with their line, the reactions
of the air, the share that gets through a smooth hill, the map of three hydrogen atoms, and the small things that come back on the
pages: a walker, a pass, a line on the ground, a top with its levels.

Each number is computed here from the constants or from the data in data/, and an `assert` compares it with the text.
"""

from math import cosh

import numpy as np
from _p6_12 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, SMALL, STORE, WAY, arrow, card, chance, cos, cross, curve,
                    exp, graph, hatch, invented, log, log10, measured, page, pi, place3, places, radians, rect, rows, sin, spring, sqrt,
                    start, ten, tint, under, words)
from _p6_05 import two_atoms
from _p6_numbers import DALTON, H, K_B, KELVIN_CM, MASS, N_A, R, THETA_R, thermal_wavelength

ROOM = 298.15


def often(t):
    """kT/h in 1/s."""
    return K_B * t / H


assert [f"{often(t):.4g}" for t in (298.15, 300, 500, 700)] == ["6.212e+12", "6.251e+12", "1.042e+13", "1.459e+13"]


# ---------------------------------------------------------------------------------------------- balls
def pair_mass(a, b):
    """In daltons."""
    return a * b / (a + b)


def by_collisions(a, b, d, t):
    """The disc times the mean relative speed, in cm3/s; the masses in daltons, d in metres."""
    return pi * d * d * sqrt(8 * K_B * t / (pi * pair_mass(a, b) * DALTON)) * 1e6


def by_states(a, b, d, t):
    """kT/h times the open states of the pair divided by those of the two balls, in cm3/s."""
    flying = (thermal_wavelength(a, t) * thermal_wavelength(b, t) / thermal_wavelength(a + b, t)) ** 3
    turning = 8 * pi**2 * pair_mass(a, b) * DALTON * d * d * K_B * t / H**2
    return often(t) * flying * turning * 1e6


LIGHT = (1.008, 2.016, 2e-10)                                       # H and H2 that touch at 0.20 nm
for _t in range(100, 2001, 10):                                     # 191 temperatures
    assert abs(by_states(*LIGHT, _t) / by_collisions(*LIGHT, _t) - 1) < 1e-12
assert f"{by_collisions(*LIGHT, 300):.3g}" == "3.86e-10"


def tiles(d, t, m=pair_mass(1.008, 2.016)):
    """The open states of turning of a pair with the distance d in nm: the ball in tiles of the side Lambda."""
    return 4 * pi * d * d / (thermal_wavelength(m, t) * 1e9) ** 2


assert f"{tiles(0.2, 300):.1f}" == "33.3" or f"{tiles(0.2, 300):.1f}" == "33.2"

# ---------------------------------------------------------------------------------------------- hydrogen iodide
IODIDE = [(float(r["T_K"]), float(r["k_found"]) * 22.414 / 60 / 2) for r in rows("P4/hydrogen-iodide-1899/extract/table-21.csv")]
_x, _y = [1 / t for t, _ in IODIDE], [log(k) for _, k in IODIDE]
_mx, _my = sum(_x) / 9, sum(_y) / 9
_slope = sum((a - _mx) * (b - _my) for a, b in zip(_x, _y)) / sum((a - _mx) ** 2 for a in _x)
HILL, LN_A = -_slope * R / 1000, _my - _slope * _mx                  # kJ/mol; A in L/(mol s)
A_BALLS = 0.5 * sqrt(exp(1)) * by_collisions(127.912, 127.912, 0.35e-9, 700) * N_A / 1000
assert f"{HILL:.1f}" == "185.7" and f"{exp(LN_A):.2g}" == "4.4e+10" and f"{A_BALLS:.2g}" == "9.2e+10"
assert f"{dict(IODIDE)[700.0]:.3g}" == "0.000579" and round(IODIDE[0][1] / IODIDE[-1][1], -4) == 110000


# ---------------------------------------------------------------------------------------------- turns and shakes
def shake(wave, t):
    """The open states of a shaking with the step wave in 1/cm."""
    return 1 / (1 - exp(-KELVIN_CM * wave / t))


ONE_TURN = sqrt(700 / THETA_R["HI"])
assert f"{ONE_TURN:.1f} {shake(500, 700):.2f} {ONE_TURN / shake(500, 700):.1f}" == "8.7 1.56 5.6"
LOST = {"O + O3": 2, "O + H2O2": 2, "HO + H2": 3, "HO + NH3": 4, "HO + O3": 4, "NO + O3": 4, "NO2 + O3": 5}
TEX = {"O + O3": "O + O$_3$", "O + H2O2": "O + H$_2$O$_2$", "HO + H2": "HO + H$_2$", "HO + NH3": "HO + NH$_3$", "HO + O3": "HO + O$_3$",
       "NO + O3": "NO + O$_3$", "NO2 + O3": "NO$_2$ + O$_3$"}
AIR = {}
for _r in rows("P4/air-factors-2004/extract/seven-pairs.csv"):
    _d = sqrt(0.35e-18 / pi)
    AIR[_r["pair"]] = float(_r["A_cm3_per_s"]) / (sqrt(exp(1)) * by_collisions(float(_r["M1_g_per_mol"]), float(_r["M2_g_per_mol"]), _d, ROOM))
assert sorted(AIR) == sorted(LOST) and f"{AIR['NO2 + O3']:.2g} {AIR['O + O3']:.2g}" == "0.00047 0.019"
assert all(1 / 18.0 < v ** (1 / LOST[n]) < 1 / 3.4 for n, v in AIR.items())


# ---------------------------------------------------------------------------------------------- the smooth hill
SMOOTH, LIGHT_STEP = 36.8, 1499.0                                   # kJ/mol, and the sharpness of the top as a wave number for H
_PER_CM = H * 2.99792458e10 * N_A / 1000                             # kJ/mol


def through(e, wave=LIGHT_STEP, top=SMOOTH):
    """The share that gets through the hill top / cosh(x)^2 at the energy e in kJ/mol, by the wave equation."""
    g = 2 * top / (wave * _PER_CM)
    a, b = np.sinh(pi * g * np.sqrt(np.asarray(e, float) / top)) ** 2, cosh(pi / 2 * sqrt(4 * g * g - 1)) ** 2
    return a / (a + b)


def raised(t, wave=LIGHT_STEP, top=SMOOTH):
    """By which factor the tunnel raises the rate over the hill."""
    rt = R * t / 1000
    e = np.linspace(1e-6, top + 40 * rt, 40001)
    return float((through(e, wave, top) * np.exp(-(e - top) / rt)).sum() * (e[1] - e[0]) / rt)


assert f"{float(through(30)):.2f} {float(through(30, LIGHT_STEP / sqrt(2))):.2f}" == "0.09 0.03"
assert [f"{raised(t):.3g}" for t in (300, 1000)] == ["12", "1.26"] or [round(raised(300)), round(raised(1000), 2)] == [12, 1.26]


# ---------------------------------------------------------------------------------------------- the crossings of the moving figure
def crossing_points(n):
    """The place on a ring of 10 m, the lane and the speed at warmth 1 of n points; the line stands at 5 m. As in the moving figure."""
    start(6)
    out = []
    for _ in range(n):
        x, lane, r, a = 10 * chance(), chance(), sqrt(-2 * log(chance())), 2 * pi * chance()
        out.append((x, lane, r * cos(a)))
    return out


def crossings(crowd, warmth, time):
    """How often one of the first points goes over the line to the right. A point that goes round the ring comes again."""
    return sum(int((x + v * sqrt(warmth) * time - 5) // 10) - int((x - 5) // 10) for x, _, v in crossing_points(60)[:crowd] if v > 0)


COUNTED = crossings(30, 4, 5)


# ---------------------------------------------------------------------------------------------- the map of three hydrogen atoms
def _bends(x, y):
    """The second derivatives of the natural cubic spline through the columns of y."""
    n, h = len(x), np.diff(x)
    m, r = np.zeros((n, n)), np.zeros_like(y)
    m[0, 0] = m[-1, -1] = 1
    for i in range(1, n - 1):
        m[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    return np.linalg.solve(m, r)


_table = rows("P4/three-hydrogens/extract/map.csv")
_GRID = np.array(sorted({float(r["a_pm"]) for r in _table} | {float(r["b_pm"]) for r in _table}))
_Z = np.full((len(_GRID), len(_GRID)), np.nan)
for _r in _table:
    _i, _j = (int(np.searchsorted(_GRID, float(_r[k]))) for k in ("a_pm", "b_pm"))
    _Z[_i, _j] = _Z[_j, _i] = float(_r["energy_kJ_per_mol"])
assert not np.isnan(_Z).any()
_ZA = _bends(_GRID, _Z)
_ZB, _ZAB = _bends(_GRID, _Z.T).T, _bends(_GRID, _ZA.T).T


def _weights(v):
    i = int(np.clip(np.searchsorted(_GRID, v) - 1, 0, len(_GRID) - 2))
    h, b = _GRID[i + 1] - _GRID[i], (v - _GRID[i]) / (_GRID[i + 1] - _GRID[i])
    a = 1 - b
    return slice(i, i + 2), np.array([a, b]), np.array([a**3 - a, b**3 - b]) * h * h / 6


def surface(a, b):
    """The energy of three hydrogen atoms in a row in kJ/mol, a smooth surface through the points of the map; a and b in pm."""
    (k, u, du), (m, w, dw) = _weights(a), _weights(b)
    return float(u @ _Z[k, m] @ w + du @ _ZA[k, m] @ w + u @ _ZB[k, m] @ dw + du @ _ZAB[k, m] @ dw)


TOP_AT = min((surface(v, v), v) for v in np.linspace(80, 110, 301))[1]
assert abs(surface(TOP_AT, TOP_AT) - 41.6) < 0.05


def the_map(c, g, levels=(5, 10, 20, 50, 100, 200, 300, 400), box=(50, 260), n=84, color="#8A6D3B"):
    """Lines of equal energy on the frame g."""
    from chb.figlib import physics as pl
    for v in levels:
        for line in pl.contour(surface, (*box, *box), v, n=n):
            c.path([g(*q) for q in line], color=tint(color, 0.35), width=1.1 if v in (100, 200) else 0.7, layer=FILL)


# ---------------------------------------------------------------------------------------------- drawing
def walker(c, x, y, h=0.8, color=WAY, fast=1.0, left=False, light=False):
    """A person who walks to the right; (x, y) is the place of the feet, h the height. A longer step says faster."""
    k = -h if left else h
    kw = {"color": tint(color, 0.45) if light else color, "width": 1.7 if h > 0.6 else 1.2}
    c.circle((x + 0.05 * k, y + 0.88 * h), 0.12 * h, fill="white" if light else color, layer=MARK, **kw)
    c.segment((x + 0.03 * k, y + 0.76 * h), (x, y + 0.40 * h), **kw)
    for s in (1, -1):
        c.path([(x, y + 0.40 * h), (x + 0.075 * (1 + fast) * s * k, y + 0.21 * h), (x + s * k * (0.10 + 0.13 * fast) - 0.04 * k, y)], **kw)
        c.segment((x + 0.02 * k, y + 0.68 * h), (x + 0.20 * s * k, y + 0.45 * h), **kw)


def ridge(x, x0, x1, base, high, sharp=2.2):
    """The height of a smooth pass between x0 and x1."""
    u = (2 * x - x0 - x1) / (x1 - x0) * sharp
    return base + high / cosh(u) ** 2


def slope(c, x0, x1, base, high, sharp=2.2, color="ink", width=1.8, foot=None, n=80):
    """The line of a pass; foot is the lowest edge of the tinted ground under it. Gives back its height as a function."""
    at = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    pts = [(x, ridge(x, x0, x1, base, high, sharp)) for x in at]
    if foot is not None:
        c.path([(x0, foot), *pts, (x1, foot)], closed=True, color=None, fill=tint(STORE, 0.84), layer=BACK)
    c.path(pts, color=color, width=width)
    return lambda x: ridge(x, x0, x1, base, high, sharp)


def line(c, p, q, color=ENERGY, width=2.4):
    """The line that divides the start from the end."""
    c.segment(p, q, color=color, width=width)


def ball(c, x, y, r=0.3, color=WAY, k=0.45, name=None):
    c.circle((x, y), r, color=color, width=1.0, fill=tint(color, k), layer=MARK)
    if name:
        words(c, x, y, name, size=SMALL)


def steps(c, x0, x1, ys, color="ink", width=1.2):
    """Levels at the heights ys."""
    for y in ys:
        c.segment((x0, y), (x1, y), color=color, width=width)


def table(c, x0, x1, tops, columns, heads, body, color=GREY, size=None):
    """Rows of words with a thin line under each. tops has the height of the middle of each row, the head first."""
    for x, s in zip(columns, heads):
        words(c, x, tops[0], s, pos="right", size=SMALL, color=color)
    c.segment((x0, (tops[0] + tops[1]) / 2 + 0.06), (x1, (tops[0] + tops[1]) / 2 + 0.06), width=0.9)
    for i, (y, row) in enumerate(zip(tops[1:], body)):
        for x, s in zip(columns, row):
            if s:
                words(c, x, y, s, pos="right", **({"size": size} if size else {}))
        if i < len(body) - 1:
            m = (y + tops[i + 2]) / 2
            c.segment((x0, m), (x1, m), color=tint(GREY, 0.6), width=0.5)


__all__ = ["A_BALLS", "AIR", "arrow", "BACK", "ball", "by_collisions", "by_states", "card", "chance", "cos", "cosh", "COUNTED", "cross",
           "crossing_points", "crossings", "curve", "DALTON", "ENERGY", "exp", "FACTOR", "FILL", "FULL", "graph", "GREY", "H", "hatch",
           "HILL", "invented", "IODIDE", "K_B", "KELVIN_CM", "LIGHT", "LIGHT_STEP", "line", "LN_A", "log", "log10", "LOST", "MANY", "MARK",
           "MASS", "MEASURED", "measured", "N_A", "often", "ONE_TURN", "page", "pair_mass", "pi", "place3", "places", "R", "radians",
           "raised", "rect", "ridge", "ROOM", "rows", "shake", "sin", "slope", "SMALL", "SMOOTH", "spring", "sqrt", "start", "steps",
           "STORE", "surface", "table", "ten", "TEX", "the_map", "thermal_wavelength", "through", "tiles", "tint", "TOP_AT", "two_atoms",
           "under", "walker", "WAY", "words"]
