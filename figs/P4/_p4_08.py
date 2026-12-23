"""Shared by the figures of P4, Chapter 8: the map of three hydrogen atoms, the pass, the best way, the count, and the line of Eyring.

The bond that forms is brown and the bond that breaks is blue, as in the whole volume. The pass is purple. A way over the pass is green, and a
way back is red. The numbers of the text are checked here and in the programs with an `assert`.
"""

import functools
import math
import os

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint
from _p4_01 import card, dots, frame, lines, rings
from _p4_05 import N2O5, SOLID, area, bar, mix, text

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PASS, WAY, INK, LAND = HIDDEN, FORWARD, "#334155", "#8A6D3B"
R, KB, PLANCK, NA, CAL = 8.314462618, 1.380649e-23, 6.62607015e-34, 6.02214076e23, 4.184
SMALL = "footnotesize"


# ------------------------------------------------------------------------------------------------ the equation of Eyring
def often(t):
    """The number in front, k_B T/h in 1/s."""
    return KB * t / PLANCK


def constant(g, t):
    """The constant (1/s) for the height g in kJ/mol."""
    return often(t) * math.exp(-g * 1e3 / R / t)


def height(k, t):
    """The height in kJ/mol for the constant k in 1/s."""
    return R * t * math.log(often(t) / k) / 1e3


assert f"{often(298.15):.3g}" == "6.21e+12" and round(height(1, 298.15), 1) == 73.0


class Eyring:
    """The least squares line of ln(k/T) against 1/T with equal weights; t in K."""

    def __init__(self, t, k):
        self.t, self.k = np.array(t, float), np.array(k, float)
        self.x, self.y = 1 / self.t, np.log(self.k / self.t)
        self.n, self.xm, self.ym = len(self.x), self.x.mean(), self.y.mean()
        self.sxx = ((self.x - self.xm) ** 2).sum()
        self.b = ((self.x - self.xm) * (self.y - self.ym)).sum() / self.sxx
        self.a = self.ym - self.b * self.xm
        self.s = math.sqrt(((self.y - self.a - self.b * self.x) ** 2).sum() / (self.n - 2))
        self.dh, self.ds = -self.b * R / 1e3, (self.a - math.log(KB / PLANCK)) * R

    def line(self, x):
        return self.a + self.b * np.asarray(x, float)

    def u(self, x):
        """The standard error of the line at x = 1/T."""
        return self.s * np.sqrt(1 / self.n + (np.asarray(x, float) - self.xm) ** 2 / self.sxx)


GAS = Eyring(N2O5.t + 273.15, N2O5.k)
assert (round(GAS.dh, 1), round(GAS.ds, 1), round(R * GAS.u(0), 1), round(GAS.a, 2)) == (101.0, 8.2, 3.3, 24.75)


# ------------------------------------------------------------------------------------------------ the map of H + H2
def _bends(x, y):
    """The second derivatives of the natural cubic spline through y, which may have several columns."""
    n, h = len(x), np.diff(x)
    m, r = np.zeros((n, n)), np.zeros_like(y)
    m[0, 0] = m[-1, -1] = 1
    for i in range(1, n - 1):
        m[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    return np.linalg.solve(m, r)


def _weights(x, v):
    """The interval of v and the four weights of the spline there: two for the values and two for the second derivatives."""
    i = int(np.clip(np.searchsorted(x, v) - 1, 0, len(x) - 2))
    h, b = x[i + 1] - x[i], (v - x[i]) / (x[i + 1] - x[i])
    a = 1 - b
    return i, np.array([a, b]), np.array([(a ** 3 - a), (b ** 3 - b)]) * h * h / 6


def _read(name):
    return pl.read_table(os.path.join(ROOT, "data", "P4", "three-hydrogens", "extract", name))


def _map():
    t = _read("map.csv")
    grid = np.unique(np.concatenate([t["a_pm"], t["b_pm"]]))
    z = np.full((len(grid), len(grid)), np.nan)
    i, j = np.searchsorted(grid, t["a_pm"]), np.searchsorted(grid, t["b_pm"])
    z[i, j] = z[j, i] = t["energy_kJ_per_mol"]
    assert len(t["a_pm"]) == 946 and not np.isnan(z).any()
    return grid, z


GRID, Z = _map()
ZA = _bends(GRID, Z)
ZB, ZAB = _bends(GRID, Z.T).T, _bends(GRID, ZA.T).T


@functools.lru_cache(maxsize=None)
def energy(a, b):
    """The energy of three hydrogen atoms in a row, in kJ/mol above H + H2: a smooth surface through the points of the map."""
    i, u, du = _weights(GRID, a)
    j, w, dw = _weights(GRID, b)
    k, l = slice(i, i + 2), slice(j, j + 2)
    return float(u @ Z[k, l] @ w + du @ ZA[k, l] @ w + u @ ZB[k, l] @ dw + du @ ZAB[k, l] @ dw)


_fine = np.linspace(80, 110, 301)
_diag = [energy(v, v) for v in _fine]
TOP_AT, TOP = float(_fine[int(np.argmin(_diag))]), float(min(_diag))


def _way():
    """The steepest way down from the pass on the drawn map, to the right (a grows), in steps of 0.25 pm: a, b, length, energy."""
    p, out, s = np.array([TOP_AT + 0.6, TOP_AT - 0.6]), [(TOP_AT, TOP_AT, 0.0, TOP)], 0.6 * math.sqrt(2)
    h, d = 0.25, 0.4

    def down(q):
        g = np.array([energy(q[0] + d, q[1]) - energy(q[0] - d, q[1]), energy(q[0], q[1] + d) - energy(q[0], q[1] - d)])
        return -g / np.hypot(*g)
    while p[0] < 245 and len(out) < 900:
        out.append((p[0], p[1], s, energy(*p)))
        k = down(p + h / 2 * down(p))
        p, s = p + h * k, s + h
    return np.array(out)


WAY_HALF = _way()
WAY_A = np.concatenate([WAY_HALF[::-1, 0], WAY_HALF[1:, 1]])          # from the start (a large) over the pass to the end (b large)
WAY_B = np.concatenate([WAY_HALF[::-1, 1], WAY_HALF[1:, 0]])
WAY_S = np.concatenate([-WAY_HALF[::-1, 2], WAY_HALF[1:, 2]])
WAY_E = np.concatenate([WAY_HALF[::-1, 3], WAY_HALF[1:, 3]])


def on_the_way(s):
    """a, b and the energy at the length s (pm) along the best way, counted from the pass."""
    return tuple(float(np.interp(s, WAY_S, v)) for v in (WAY_A, WAY_B, WAY_E))


def bands(c, f, values, fills, over, n=84):
    """The map as nested filled regions: the region below each value gets its colour, the largest value first. `over` fills the rest."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.path([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], closed=True, color=None, fill=over, layer=FILL)
    hx, hy = (x1 - x0) / n, (y1 - y0) / n

    def walled(a, b):
        return energy(a, b) if x0 - 1e-6 < a < x1 + 1e-6 and y0 - 1e-6 < b < y1 + 1e-6 else 1e7
    for v, k in sorted(zip(values, fills, strict=True), reverse=True):
        for p in pl.contour(walled, (x0 - hx, x1 + hx, y0 - hy, y1 + hy), v, n=n + 2):
            c.path([f(min(max(a, x0), x1), min(max(b, y0), y1)) for a, b in p], closed=True, color=None, fill=k, layer=FILL)


VALLEY, HILL = "#D5EBDD", "#E9DCC3"
STEPS = (10, 20, 30, 40, 50, 75, 100, 150, 200, 250, 300, 350, 400)


def the_map(c, f, values=STEPS, n=84):
    """The drawn map of three hydrogen atoms: green in the valleys, brown on the hills."""
    m = len(values) - 1
    bands(c, f, values, [mix(VALLEY, HILL, (i / m) ** 0.8) for i in range(m + 1)], mix(HILL, "#C9B48C", 0.55), n)
    levels(c, f, values, [mix("#3F7F63", LAND, min(1, 1.4 * i / m)) for i in range(m + 1)], 0.55, n)
    c.path([f(a, b) for a, b in ((f.xr[0], f.yr[0]), (f.xr[1], f.yr[0]), (f.xr[1], f.yr[1]), (f.xr[0], f.yr[1]))], closed=True, color="muted", width=0.7)


def levels(c, f, values, colors, width=0.8, n=150):
    """Lines of equal energy of the map in the frame f."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    for v, k in zip(values, colors, strict=True):
        for p in pl.contour(energy, (x0, x1, y0, y1), v, n=n):
            c.path([f(*q) for q in p], color=k, width=width)


# ------------------------------------------------------------------------------------------------ signs
def ball(c, x, y, r=0.32, color=GREY, words="H", k=0.7, **kw):
    """An atom as a disc with its letter."""
    c.circle((x, y), r, n=60, color=color, fill=tint(color, k), width=1.0)
    if words:
        c.text((x, y), words, pos="center", **kw)


def walker(c, x, y, h=0.75, color=INK, back=False):
    """A person on the way; back=True looks to the left."""
    pl.person(c, (x, y), h, arm=-120.0 if back else -60.0, lean=-0.06 * h if back else 0.06 * h, color=color)


def bond(c, x0, x1, y, color, dash="solid", width=2.2):
    c.segment((x0, y), (x1, y), color=color, width=width, dash=dash)


def land(c, pts, base, color=LAND, k=0.75, edge=True):
    """The ground below a curve, down to the height base."""
    pts = [tuple(p) for p in pts]
    c.path([*pts, (pts[-1][0], base), (pts[0][0], base)], closed=True, color=None, fill=tint(color, k), layer=FILL)
    if edge:
        c.path(pts, color=color, width=1.4)


def boxed(c, x0, y0, x1, y1, *words, color=INK, k=0.92, step=0.42, size=SMALL):
    """Words on a card, in the middle of it."""
    card(c, x0, y0, x1, y1, color=color, fill=tint(color, k))
    y = (y0 + y1) / 2 + (len(words) - 1) * step / 2
    for i, w in enumerate(words):
        c.text(((x0 + x1) / 2, y - i * step), w, pos="center", size=size)


def turn(c, p, q, r=0.3, color=PASS, width=1.2):
    """A round arrow about the middle of the bond from p to q: this bond turns."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n, m = np.array([-u[1], u[0]]), (p + q) / 2
    pts = [tuple(m + 0.38 * r * math.cos(a) * u + r * math.sin(a) * n) for a in np.radians(np.linspace(125, 400, 40))]
    c.path(pts, color=color, width=width)
    c.arrow(pts[-3], tuple(np.array(pts[-1]) + 0.35 * (np.array(pts[-1]) - np.array(pts[-3]))), color=color, width=width)


# The exchange H + H2 (cm3 per second and pair). The count is the one of ex:pas-hydrogen at other temperatures. The quantum computation and the
# constants of Schulz and Le Roy (1965) are from the review of 2014 (key lique2014): sums over its Table I, and our reading of its figure 4.
COUNT = {200: 3.75e-20, 300: 5.29e-17, 500: 1.79e-14, 700: 2.36e-13, 1000: 1.87e-12, 1500: 1.16e-11}
QUANTUM = {200: 1.81e-18, 300: 2.76e-16, 500: 3.44e-14, 700: 3.29e-13, 1000: 2.03e-12, 1500: 9.57e-12}
FLASK = {301: 2.77e-16, 323: 5.00e-16, 344: 7.91e-16, 364: 1.37e-15, 383: 2.03e-15, 404: 3.34e-15, 423: 5.24e-15, 444: 7.72e-15}


def through(points):
    """log10 k as a smooth function of the temperature through the given points, drawn over 1/T."""
    x = np.array([1 / t for t in points][::-1])
    y = np.log10(np.array(list(points.values())[::-1]))
    w = _bends(x * 1e3, y)

    def f(t):
        i, a, b = _weights(x * 1e3, 1e3 / t)
        return float(a @ y[i:i + 2] + b @ w[i:i + 2])
    return f


__all__ = ["BACK", "CAL", "Eyring", "FILL", "FORMED", "FORWARD", "FULL", "GAS", "GREY", "GRID", "INK", "KB", "LAND", "N2O5", "NA", "PASS", "PLANCK",
           "R", "SMALL", "SOLID", "TOP", "TOP_AT", "UNDER", "USED", "WAY", "WAY_A", "WAY_B", "WAY_E", "WAY_S", "WIDE", "Z", "area", "ball", "bar",
           "bond", "boxed", "card", "constant", "dots", "energy", "frame", "height", "land", "levels", "lines", "math", "mix", "np", "often",
           "on_the_way", "page", "pl", "rings", "text", "tint", "walker", "_read", "bands", "the_map", "turn", "through", "COUNT", "QUANTUM", "FLASK"]
