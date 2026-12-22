"""Shared by the figures of P1, Chapter 4: the colours of the chapter, the numbers of the old papers, and a few things
that are drawn more than once.

Negative charge and the electron are always blue, positive charge and the nucleus are always brown, a glowing screen is
green, and gold leaf is yellow. Each number that the text of the chapter gives is checked here with an `assert`.
"""

import math
import random

from chb.figlib import BACK, tint

NEG = "#2B6CB0"          # negative charge, the electron
POS = "#B45309"          # positive charge, the nucleus
GLOW = "#15803D"         # light on a screen
GOLD = "#B7951F"         # gold leaf
METAL = "#6B7280"        # plates, cylinders and slits

# ------------------------------------------------------------- the ray of 1897 (thomson1897, second table, first line)
TH_SHIFT, TH_FAR = 8.0, 110.0          # the patch moves 8 for each 110 of path
TH_FIELD = 1.5e10 * 1e-8 * 100         # V/m: 1.5e10 units of the paper are 150 V/cm
TH_B = 5.5e-4                          # T: 5.5 gauss
TH_LONG, TH_GAP = 0.05, 0.015          # m: the length of the plates and the distance between them
TH_VOLT = TH_FIELD * TH_GAP
TH_SPEED = TH_FIELD / TH_B
TH_QM = TH_FIELD * (TH_SHIFT / TH_FAR) / (TH_B ** 2 * TH_LONG)
assert round(TH_VOLT) == 225 and f"{TH_SPEED:.1e}" == "2.7e+07" and f"{TH_QM:.1e}" == "7.2e+10"
TH_MQ = (1.3e-7, 1.1e-7, 1.2e-7, 1.5e-7, 1.5e-7, 1.3e-7, 1.1e-7)       # g for each unit of charge of the paper (10 C)
TH_ALL = sorted(1e4 / x for x in TH_MQ)                                # C/kg
assert f"{TH_ALL[0]:.1e}" == "6.7e+10" and f"{TH_ALL[-1]:.1e}" == "9.1e+10"
QM_E, QM_P = 1.75882000838e11, 9.5788331430e7                          # C/kg, CODATA 2022
assert round(QM_E / QM_P) == 1836 and round(QM_E / TH_QM, 1) == 2.4 and round(TH_QM / QM_P, -1) == 750

# ------------------------------------------------------------- the flashes of 1913 (geiger1913, Table II, gold)
FLASHES = {150: 33.1, 135: 43.0, 120: 51.9, 105: 69.5, 75: 211, 60: 477, 45: 1435, 37.5: 3300, 30: 7800, 22.5: 27300,
           15: 132000}
assert round(FLASHES[22.5] / FLASHES[150], -1) == 820 and round(FLASHES[60] / FLASHES[150]) == 14
assert round(FLASHES[15] / FLASHES[150], -2) == 4000


def dots_in_circle(n, r, seed, gap):
    """n places in a circle of radius r, no two of them nearer than gap."""
    rnd, out = random.Random(seed), []
    for _ in range(400000):
        if len(out) == n:
            return out
        x, y = rnd.uniform(-r, r), rnd.uniform(-r, r)
        if x * x + y * y < (r - gap) ** 2 and all((x - a) ** 2 + (y - b) ** 2 > gap * gap for a, b in out):
            out.append((x, y))
    raise RuntimeError("no room for the dots")


def sign_disc(c, p, sign, r):
    """A small charge: a filled disc with its sign, drawn with strokes, so that it is sharp at every size."""
    col = POS if sign > 0 else NEG
    c.circle(p, r, color=None, fill=col)
    k = 0.55 * r
    c.segment((p[0] - k, p[1]), (p[0] + k, p[1]), color="white", width=0.7)
    if sign > 0:
        c.segment((p[0], p[1] - k), (p[0], p[1] + k), color="white", width=0.7)


def plate(c, x0, x1, y, h, sign=0):
    """A metal plate seen from the side, with the signs of its charge along it."""
    c.rounded_rect(x0, y, x1, y + h, 0.03, color="ink", width=0.6, fill=tint(METAL, 0.6))
    if sign:
        n = 5
        for i in range(n):
            x = x0 + (x1 - x0) * (i + 0.5) / n
            col = POS if sign > 0 else NEG
            y1 = y + h / 2
            c.segment((x - 0.09, y1), (x + 0.09, y1), color=col, width=1.0)
            if sign > 0:
                c.segment((x, y1 - 0.09), (x, y1 + 0.09), color=col, width=1.0)


def glass(c, pts, **kw):
    c.path(pts, closed=True, color="muted", width=0.9, fill=tint(METAL, 0.93), layer=BACK, **kw)


def arc_pts(x, y, r, a0, a1, n=40, k=1.0):
    return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             y + k * r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

# ------------------------------------------------------------- the oil drops of Millikan
# millikan1917, Table VII: thirteen charges that one drop had in about four hours, in a unit of that experiment
DROP = (19.66, 24.60, 29.62, 34.47, 39.38, 44.42, 49.41, 53.91, 59.12, 63.68, 68.65, 78.34, 83.22)
UNIT = 4.917
DROP_N = [round(q / UNIT) for q in DROP]
assert DROP_N == [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17] and max(abs(q - UNIT * n) for q, n in zip(DROP, DROP_N, strict=True)) < 0.38
# millikan1913, Table VI, drop 14: the mean time of the fall, and the times of the rise in their order (seconds)
FALL14 = 18.730
RISE14 = (46.172, 17.896, 17.818, 46.328, 46.258, 46.266, 67.473, 67.148, 67.148, 17.896, 15.868, 15.854, 730.0, 23.376,
          23.504, 65.416, 118.970, 622.8)
STEP14 = 0.006844                       # 1/s, the mean of the last column of the table
CHARGE14 = [(1 / FALL14 + 1 / t) / STEP14 for t in RISE14]
assert [round(q) for q in CHARGE14] == [11, 16, 16, 11, 11, 11, 10, 10, 10, 16, 17, 17, 8, 14, 14, 10, 9, 8]
assert max(abs(q - round(q)) for q in CHARGE14) < 0.07


def misfit(u):
    """How far the thirteen charges are from whole numbers of the unit u: the root of the mean square, in units."""
    return math.sqrt(sum((q / u - round(q / u)) ** 2 for q in DROP) / len(DROP))


BEST = min((misfit(k / 1000), k / 1000) for k in range(2200, 12001))
assert round(BEST[1], 2) == 4.91 and round(BEST[0], 2) == 0.04
assert min(misfit(k / 100) for k in range(520, 1201)) > 0.24

# ------------------------------------------------------------- the foil of gold
CUBE = 407.825                          # pm, the edge of the cube of gold with four atoms (cod9008463)
CELL = (CUBE ** 3 / 4) ** (1 / 3)       # pm, the side of a cube with the room of one atom
ALPHA = 7.68682                         # MeV, the alpha particles of polonium-214, the RaC' of 1913 (iaealivechart2026)
HILL = 2 * 79 * 1.4399645               # MeV fm: the energy at the distance r from a gold centre is HILL/r
NEAR = HILL / ALPHA                     # fm, where a head-on particle turns back
NUCLEUS = 5.4371 * math.sqrt(5 / 3)     # fm, the radius of an even ball with the measured charge radius of gold-197
assert round(CELL) == 257 and round(4e5 / CELL, -1) == 1560 and f"{NEAR:.1f}" == "29.6"
assert round(CELL ** 2 * 1e6 / (math.pi * NEAR ** 2 / 4) * CELL / 4e5, -2) == 61600      # one in 61,600 beyond 90 degrees
assert round(1000 * 1.5 * HILL / (CELL * 500), 1) == 2.7 and round(1.5 * NEAR) == 44     # keV for the fat ball; fm
assert round(NUCLEUS, 1) == 7.0 and round(CELL * 500 / NUCLEUS, -2) == 18300
FOIL = 4e5 / CELL ** 3                  # atoms in each pm^2 of a foil of 0.4 micrometres
HITS = FOIL * math.pi * (CELL / 2) ** 2  # fat atoms on the way of one particle
KICK = math.degrees(NEAR / (CELL * 500))  # twice the largest turn by one fat atom; the mean of the squares is KICK^2/6
SPREAD = math.sqrt(HITS / 6) * KICK     # degrees, the root of the mean square after the foil
assert round(HITS, -2) == 1200 and f"{KICK / 2:.4f}" == "0.0066" and f"{SPREAD:.2f}" == "0.19"
assert math.exp(-(1 / SPREAD) ** 2) < 1e-12     # the part that turns by more than one degree
assert round(math.sqrt(CELL ** 2 / 1560 / 20000) * 1000) == 46                           # fm, from the count of 1909

# ------------------------------------------------------------- the X-ray lines of Moseley
# moseley1913, Table I: the angles of the two lines in the third order (degrees) and the atomic weight of that time
PLATE = {"Ca": (20, 36.7, 33.3, 40.09), "Ti": (22, 29.3, 26.6, 48.1), "V": (23, 26.55, 24.05, 51.06),
         "Cr": (24, 24.1, 21.8, 52.0), "Mn": (25, 22.0, 19.9, 54.93), "Fe": (26, 20.2, 18.25, 55.85),
         "Co": (27, 18.6, 16.8, 58.97), "Ni": (28, 17.15, 15.5, 58.68), "Cu": (29, 15.95, 14.4, 63.57),
         "Zn": (30, 14.85, 13.4, 65.37)}
# moseley1914, Table I and Table II: the wavelength of the strongest line in 100 pm, K series and L series
K_LINE = {13: 8.364, 14: 7.142, 17: 4.750, 19: 3.759, 20: 3.368, 22: 2.758, 23: 2.519, 24: 2.301, 25: 2.111, 26: 1.946,
          27: 1.798, 28: 1.662, 29: 1.549, 30: 1.445, 39: 0.838, 40: 0.794, 41: 0.750, 42: 0.721, 44: 0.638, 46: 0.584,
          47: 0.560}
L_LINE = {40: 6.091, 41: 5.749, 42: 5.423, 44: 4.861, 45: 4.622, 46: 4.385, 47: 4.170, 57: 2.676, 58: 2.567, 60: 2.382,
          62: 2.208, 63: 2.130, 64: 2.057, 73: 1.525, 74: 1.486, 76: 1.397, 77: 1.354, 78: 1.316, 79: 1.287}
LIGHT = 299792458.0


def root(wave):
    """The square root of the frequency in units of 10^8 root(Hz), for a wavelength in 100 pm."""
    return math.sqrt(LIGHT / (wave * 1e-10)) / 1e8


def line_fit(xs, ys):
    """Slope and the x where the line of least squares meets the axis."""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
    return s, mx - my / s


K_FIRST = [z for z in K_LINE if z <= 30]
STEP, SHIFT = line_fit(K_FIRST, [root(K_LINE[z]) for z in K_FIRST])
assert len(K_FIRST) == 14 and round(STEP, 3) == 0.496 and round(SHIFT, 3) == 0.963 and f"{(STEP * 1e8) ** 2:.3e}" == "2.459e+15"
assert all(abs(root(K_LINE[z]) / STEP + SHIFT - z) < 0.06 for z in K_FIRST)          # each line reads its own number
assert f"{root(K_LINE[27]) / STEP + SHIFT:.2f} {root(K_LINE[28]) / STEP + SHIFT:.2f}" == "27.00 28.05"
assert f"{root(K_LINE[47]) / STEP + SHIFT:.1f}" == "47.6"
# the angles of 1913 give the wavelengths of 1914: 3 lambda = 2 d sin(angle), with d = 845.4 pm
assert all(abs(2 * 8.454 * math.sin(math.radians(a)) / 3 - K_LINE[z]) < 0.006 for z, a, _, _ in PLATE.values())


def under(c, x, y, words, gap=15):
    """The name of the lower axis, below its numbers."""
    c.text((x, y), words, pos="below", gap=gap)


# ------------------------------------------------------------- isotopes
# masses in u (ciaaw2026) and shares of the atoms (iaealivechart2026)
CL = {35: (34.96885, 0.758), 37: (36.96590, 0.242)}
BR = {79: (78.91834, 0.5065), 81: (80.91629, 0.4935)}
CL_MEAN = sum(m * x for m, x in CL.values())
assert f"{CL_MEAN:.2f}" == "35.45" and f"{sum(m * x for m, x in BR.values()):.2f}" == "79.90"


def pattern(atoms):
    """Mass number and share of each kind of molecule, for a list of tables like CL and BR, one table for each atom."""
    out = {0: 1.0}
    for table in atoms:
        new = {}
        for a, x in out.items():
            for b, (_, y) in table.items():
                new[a + b] = new.get(a + b, 0) + x * y
        out = new
    assert abs(sum(out.values()) - 1) < 1e-12
    return dict(sorted(out.items()))


assert [f"{100 * x:.1f}" for x in pattern([CL, CL]).values()] == ["57.5", "36.7", "5.9"]


def lines_of(c, table, color=NEG, width=2.4, digits=1, gap=3, size="footnotesize"):
    """The lines of a mass spectrum with their shares in percent on top."""
    for a, x in table.items():
        c.segment((a, 0), (a, 100 * x), color=color, width=width)
        if digits is not None:
            c.text((a, 100 * x), f"{100 * x:.{digits}f}", pos="above", gap=gap, size=size)


def nucleus(c, at, p, n, r, seed=1):
    """A nucleus as a heap of p brown and n grey balls with the radius r. Gives the radius of the heap."""
    grid = sorted((math.hypot(2 * r * (i + j / 2) - 0.6 * r, 2 * r * j * math.sqrt(3) / 2 - 0.4 * r), 2 * r * (i + j / 2) - 0.6 * r,
                   2 * r * j * math.sqrt(3) / 2 - 0.4 * r) for i in range(-14, 15) for j in range(-14, 15))[:p + n]
    mx, my = sum(g[1] for g in grid) / len(grid), sum(g[2] for g in grid) / len(grid)
    kinds = ["p"] * p + ["n"] * n
    random.Random(seed).shuffle(kinds)
    for (_, x, y), kind in zip(grid, kinds, strict=True):
        c.circle((at[0] + x - mx, at[1] + y - my), r * 0.97, color="ink", width=0.4, fill=POS if kind == "p" else tint(METAL, 0.7))
    return max(math.hypot(g[1] - mx, g[2] - my) for g in grid) + r
