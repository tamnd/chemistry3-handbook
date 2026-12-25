"""Numbers and sums for Chapter 10 of I2: steps of complexes with ammonia and with en.

Sources, all read on page images on 24 December 2026:

* AMMONIA and EN: J. Bjerrum and P. Andersen, Kgl. Danske Vidensk. Selsk., Mat.-fys. Medd. 22, no. 7
  (1945), tables 2 and 1.
* COPPER_STEPS, GLASSES: J. Bjerrum, the same series, 11, no. 5 (1931), tables 4 and 3.
* LIGHT, SINGLE: J. Bjerrum, the same series, 11, no. 10 (1932), tables 24 and 26.

Every ammonia number holds in 2 mol/L of an ammonium salt, which gives it its own ionic strength. Do not mix it
with a number of `_i2_constants.py`, which is for ionic strength 0.
"""
import math

# log K1, log K2 and so on. Ammonia: 2 mol/L of an ammonium salt, 30 °C.
AMMONIA = {
    "Ni": [2.795, 2.24, 1.73, 1.19, 0.75, 0.03],
    "Co": [2.11, 1.63, 1.05, 0.76, 0.18, -0.62],
    "Zn": [2.37, 2.44, 2.50, 2.15],
}
# Copper with ammonia: 2 mol/L of an ammonium salt, 18 °C.
COPPER_K = [20.5e3, 4.67e3, 1.098e3, 0.2012e3, 0.345]
AMMONIA["Cu"] = [math.log10(k) for k in COPPER_K]
# en: 1 mol/L of a potassium salt, 30 °C; zinc 1 mol/L of another potassium salt, 25 °C.
EN = {
    "Mn": [2.73, 2.06, 0.88],
    "Fe": [4.28, 3.25, 1.99],
    "Co": [5.89, 4.83, 3.10],
    "Ni": [7.66, 6.40, 4.55],
    "Zn": [5.92, 5.15, 1.86],
}
# Thirteen glasses of copper with ammonia: total copper, total ammonia, free ammonia, held for each copper.
GLASSES = [
    (0.02136, 0.01147, 0.0000362, 0.5351), (0.01068, 0.008608, 0.0000655, 0.7998),
    (0.02135, 0.01725, 0.0000660, 0.8046), (0.01069, 0.01145, 0.0001049, 1.062),
    (0.01069, 0.01713, 0.0002380, 1.580), (0.01069, 0.02289, 0.000533, 2.092),
    (0.02136, 0.04598, 0.000559, 2.126), (0.02136, 0.05754, 0.001208, 2.637),
    (0.02136, 0.06790, 0.002635, 3.055), (0.02136, 0.06911, 0.002848, 3.102),
    (0.02136, 0.08030, 0.00641, 3.459), (0.02145, 0.08245, 0.00714, 3.511),
    (0.05365, 0.2735, 0.06275, 3.926),
]
HALF_WAY = [3.281e-5, 2.094e-4, 9.795e-4, 6.982e-3]
WAVES = [700, 676, 650, 630, 610, 590, 578, 546, 520]
# Copper with 0 to 5 ammonia, in L/(mol cm). None where nothing was measured.
SINGLE = {
    0: [None, 5.00, 3.31, 2.18, 1.27, 0.76, 0.54, 0.20, None],
    1: [18.0, 14.6, 10.9, 8.0, 5.0, 3.3, 1.9, 0.0, None],
    2: [28.4, 29.2, 26.9, 23.0, 18.7, 13.1, 10.8, 6.8, 4.0],
    3: [36.4, 37.7, 39.6, 40.9, 37.7, 33.1, 27.8, 13.8, 6.5],
    4: [28.0, 33.6, 40.8, 45.2, 51.1, 53.6, 53.1, 43.9, 29.4],
    5: [None, None, 82.6, 83.3, 76.6, 63.2, 53.5, 27.5, None],
}
# Seven of his twelve mixtures: free ammonia and what the light meter showed.
LIGHT = {
    "XII": (0.0, [None, 5.00, 3.31, 2.18, 1.27, 0.76, 0.54, 0.20, None]),
    "XI": (0.0000356, [None, 10.46, 7.98, 5.95, 4.05, 2.65, 1.91, 0.68, None]),
    "X": (0.0001021, [None, 16.46, 13.68, 11.14, 8.37, 5.92, 4.48, 1.97, None]),
    "IX": (0.0002415, [None, 22.68, 20.46, 17.70, 14.35, 10.94, 8.70, 4.66, None]),
    "VII": (0.000908, [30.8, 31.6, 31.6, 30.8, 27.8, 23.6, 20.2, 11.8, 6.39]),
    "V": (0.00513, [31.9, 34.9, 39.2, 41.8, 42.45, 41.4, 38.4, 27.25, 16.95]),
    "III": (0.1057, [None, 35.35, 41.95, 46.9, 51.1, 53.0, 52.15, 42.45, 27.7]),
}


def betas(logs):
    """1, beta1, beta2 and so on from the logarithms of the steps."""
    out = [1.0]
    for x in logs:
        out.append(out[-1] * 10 ** x)
    return out


def shares(logs, free):
    terms = [b * free ** n for n, b in enumerate(betas(logs))]
    return [t / sum(terms) for t in terms]


def mean(logs, free):
    return sum(n * s for n, s in enumerate(shares(logs, free)))


def free_from_totals(logs, metal, ligand):
    """The one free concentration that fits both totals, by halving."""
    low, high = 0.0, ligand
    for _ in range(200):
        mid = (low + high) / 2
        if mid + metal * mean(logs, mid) > ligand:
            high = mid
        else:
            low = mid
    return (low + high) / 2


def free_at_mean(logs, wanted):
    low, high = -9.0, 3.0
    for _ in range(200):
        mid = (low + high) / 2
        if mean(logs, 10 ** mid) > wanted:
            high = mid
        else:
            low = mid
    return 10 ** ((low + high) / 2)


def drops(logs):
    return [a - b for a, b in zip(logs, logs[1:])]


def counted(seats):
    """Drop of log K from one step to the next, if all seats are alike: log of K_n / K_(n+1)."""
    k = [(seats - n + 1) / n for n in range(1, seats + 1)]
    return [math.log10(a / b) for a, b in zip(k, k[1:])]


# ------------------------------------------------------------------------------------------ constants at ionic strength 0
# log K1 (EDTA, citrate and the others) for Mn, Fe, Co, Ni, Cu, Zn at 25 °C, from minteq.v4.dat of PHREEQC, as printed in the chapter.
SIX = ("Mn", "Fe", "Co", "Ni", "Cu", "Zn")
ROWS = {
    "en": [2.74, 4.26, 5.5, 7.32, 10.5, 5.66],
    "glycine": [3.19, 4.31, 5.07, 6.15, 8.57, 5.38],
    "NTA": [8.573, 10.19, 11.667, 12.79, 14.4, 11.95],
    "EDTA": [15.6, 16.0, 18.17, 20.1, 20.5, 18.0],
    "citrate": [4.28, 6.1, 6.19, 6.59, 7.57, 6.21],
    "salicylate": [6.5, 7.2, 7.43, 8.2, 11.3, 7.71],
    "glutamate": [4.95, None, 5.42, 6.47, 9.17, 6.2],
    "acetate": [1.4, 1.4, 1.38, 1.37, 2.21, 1.58],
    "sulfate": [2.25, 2.39, 2.3, 2.3, 2.36, 2.34],
    "tartrate": [3.38, 3.10, 3.05, 3.46, 3.97, 3.43],
}
HUE = ["#64748B", "#0E7490", "#15803D", "#A16207", "#C2410C", "#BE123C", "#7C3AED"]      # ions with 0 to 6 ligands, always with the number
METALS = {"Ni": "#1D4ED8", "Co": "#BE123C", "Cu": "#0F6868", "Zn": "#92400E", "Mn": "#7C3AED", "Fe": "#C2410C"}
FULLNAME = {"Ni": "nickel(II)", "Co": "cobalt(II)", "Cu": "copper(II)", "Zn": "zinc(II)", "Mn": "manganese(II)", "Fe": "iron(II)"}


class Frame:
    """A part of the page in centimetres with its own numbers: x from a to b lies between left and right, y in the same way."""

    def __init__(self, c, left, low, right, high, xs, ys):
        self.c, self.left, self.low, self.right, self.high, self.xs, self.ys = c, left, low, right, high, xs, ys

    def x(self, v):
        return self.left + (v - self.xs[0]) / (self.xs[1] - self.xs[0]) * (self.right - self.left)

    def y(self, v):
        return self.low + (v - self.ys[0]) / (self.ys[1] - self.ys[0]) * (self.high - self.low)

    def at(self, x, y):
        return self.x(x), self.y(y)

    def axes(self, xt=(), yt=(), xname="", yname="", xl=None, yl=None, grid=True):
        c = self.c
        for v in yt:
            if grid and v != self.ys[0]:
                c.segment((self.left, self.y(v)), (self.right, self.y(v)), color="light", width=0.6)
        for v in xt:
            if grid == "both" and v != self.xs[0]:
                c.segment((self.x(v), self.low), (self.x(v), self.high), color="light", width=0.6)
        c.segment((self.left, self.low), (self.right, self.low), color="ink", width=1.0)
        c.segment((self.left, self.low), (self.left, self.high), color="ink", width=1.0)
        for i, v in enumerate(xt):
            c.segment((self.x(v), self.low), (self.x(v), self.low - 0.09), color="ink", width=0.9)
            c.label((self.x(v), self.low - 0.14), xl[i] if xl else f"{v:g}", pos="below", gap=1, size="footnotesize", tick=True)
        for i, v in enumerate(yt):
            c.segment((self.left, self.y(v)), (self.left - 0.09, self.y(v)), color="ink", width=0.9)
            c.label((self.left - 0.14, self.y(v)), yl[i] if yl else f"{v:g}", pos="left", gap=1, size="footnotesize", tick=True)
        if xname:
            c.text((self.right, self.low - 0.72), xname, pos="left", gap=0)
        if yname:
            c.text((self.left, self.high + 0.3), yname, pos="right", gap=0)

    def curve(self, f, a=None, b=None, n=160, **kw):
        a, b = self.xs[0] if a is None else a, self.xs[1] if b is None else b
        pts = [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]
        self.c.path([self.at(x, y) for x, y in pts], **kw)

    def dots(self, pts, r=0.075, **kw):
        for x, y in pts:
            self.c.circle(self.at(x, y), r, **kw)


def ten(k):
    """A power of ten as the label of an axis."""
    return rf"10^{{{k}}}" if k else "1"


PLACES = [(math.sin(math.radians(60 * k)), math.cos(math.radians(60 * k))) for k in range(6)]


def bow(a, b, y, high):
    """The points of a flat bow from (a, y) to (b, y), half of an ellipse; high < 0 goes down."""
    return [((a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 40), y + high * math.sin(math.pi * k / 40)) for k in range(41)]


def ion(c, x, y, n, seats=6, r=0.42, words=True, hue="#1D4ED8", metal="#CBD5E1", number=True):
    """A metal ion as a disc with its places round it: n of them filled. A model with no angles in it."""
    c.circle((x, y), 0.56 * r, fill=metal, color="#475569", width=0.9)
    if number:
        c.label((x, y), str(n), pos="center", size="footnotesize", tick=True)
    for k in range(seats):
        a = 2 * math.pi * k / seats
        p = (x + r * math.sin(a), y + r * math.cos(a))
        c.circle(p, 0.24 * r, fill=hue if k < n else "white", color=hue if k < n else "#94A3B8", width=0.8)


def whole(parts, held, n=10):
    """Shares as whole ions out of n that hold the given number of ligands together: of all such sets the one nearest to the shares."""
    best = None

    def go(k, left, need, row):
        nonlocal best
        if k == len(parts) - 1:
            if left * k == need:
                row = [*row, left]
                miss = sum((a - n * p) ** 2 for a, p in zip(row, parts))
                if best is None or miss < best[0]:
                    best = (miss, row)
            return
        for m in range(left + 1):
            if m * k <= need:
                go(k + 1, left - m, need - m * k, [*row, m])

    go(0, n, held, [])
    return best[1]


def copper_left(numeral, w, layer=0.03):
    """The part of the light that is left at the wavelengths w behind a solution of Bjerrum's row, from the measured points: straight lines between them, a bell curve
    below 520 nm that begins with the measured slope, a flat end above 700 nm. layer is mol/L times cm."""
    import numpy as np
    pts = sorted((w, e) for w, e in zip(WAVES, LIGHT[numeral][1]) if e is not None)
    if pts[-1][0] < 700:
        pts.append((700, pts[-1][1] + (700 - pts[-1][0]) * (pts[-1][1] - pts[-2][1]) / (pts[-1][0] - pts[-2][0]) * 0.8))
    x, y = np.array(pts, float).T
    e = np.interp(w, x, y)
    top = max(y[0], 1e-6)
    slope = (math.log(y[1]) - math.log(top)) / (x[1] - x[0])
    left = w < x[0]
    width = 45.0
    d = x[0] - w[left]
    e[left] = top * np.exp(-slope * d - 0.5 * (d / width) ** 2)
    return 10 ** (-e * layer)


def check():
    for c_m, c_l, free, held in GLASSES:
        assert abs((c_l - free) / c_m - held) < 0.012, (c_m, held)
        assert abs(mean(AMMONIA["Cu"], free) - held) < 0.06, (free, held)
    assert abs(sum(AMMONIA["Ni"]) - 8.735) < 1e-9
    for numeral, (free, seen) in LIGHT.items():
        part = shares(AMMONIA["Cu"], free)
        for i, value in enumerate(seen):
            single = [SINGLE[n][i] or 0 for n in range(6)]
            if value and all(SINGLE[n][i] is not None for n in range(6) if part[n] > 0.02):
                assert abs(sum(p * e for p, e in zip(part, single)) - value) < 0.05 * value + 0.35, (numeral, i)


check()
