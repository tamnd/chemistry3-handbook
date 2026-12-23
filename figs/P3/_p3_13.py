"""Shared by the figures of P3, Chapter 13 "Heat It or Squeeze It?": the constant of the ammonia reaction at any temperature, the
mixture at balance for ideal and for real gases, the 28 points of 1923, and some words and marks.

    K(723.15)                                 # 4.90e-5, from the JANAF tables
    share(723.15, 100 * ATM)                  # the mole fraction of ammonia, ideal gases, 1 to 3
    share(723.15, 100 * ATM, real=True)       # the same by Peng and Robinson
    settle(1, 3, 0, 1, 723.15, 101.325)       # the extent in mol from amounts of N2, H2, NH3 and argon

Pressures are in bar if no other unit stands there. The canvas is in centimetres.
"""

import csv
import math

from _p3_03 import CP, GASES, ammonia_heat
from _p3_08 import blend
from _p3_12 import GREY, STOCK, cross, dot, formed, grid, lines, minus, page, ph, signed, tint, words

R = 8.314462618
ATM = 1.01325                                # bar
T25, HOT = 298.15, 723.15
FEED = (1.0, 3.0, 0.0, 0.0)                   # N2, H2, NH3, Ar
GAS23 = (23.5, 76.2, 0.0, 0.3)               # the gas of 1923, in percent
HF = -45.898                                 # kJ/mol, the heat of formation of ammonia at 298.15 K in the tables of JANAF
GOLD, SKY, LEAF, PLUM, ROSE = "#B45309", "#1D4ED8", "#0F6868", "#86198F", "#BE123C"
NITRO, HYDRO, AMMO, ARGON = "#1D4ED8", "#6B7280", "#0F6868", "#B45309"
WARM = {300: "#1D4ED8", 350: "#0E7490", 400: "#4B5563", 450: "#B45309", 500: "#BE123C", 550: "#7F1D1D"}      # °C, from cold to hot
SHIFT = 0.35                                  # kJ/mol, what the 28 points ask for with real gases


def lnK(T, shift=0.0):
    """ln K of N2 + 3 H2 = 2 NH3 at T, a smooth line through the table with the slopes of the van 't Hoff equation. A shift in the
    heat of formation of ammonia, in kJ/mol, moves the energy at every temperature by the same amount."""
    rows = [r for r in GASES["NH3"]]
    for a, b in zip(rows, rows[1:]):
        if a[0] <= T <= b[0]:
            break
    else:
        raise ValueError(T)
    u0, u1 = 1 / a[0], 1 / b[0]
    y0, y1 = 2 * a[3] * math.log(10), 2 * b[3] * math.log(10)
    m0, m1 = (-1000 * ammonia_heat(t[0]) / R for t in (a, b))
    w, x = u1 - u0, (1 / T - u0) / (u1 - u0)
    y = ((1 + 2 * x) * (1 - x) ** 2 * y0 + x * (1 - x) ** 2 * w * m0 + x * x * (3 - 2 * x) * y1 + x * x * (x - 1) * w * m1)
    return y - 2000 * shift / (R * T)


def K(T, shift=0.0):
    return math.exp(lnK(T, shift))


def K_flat(T):
    """K at T if the heat of 25 degrees held at all temperatures."""
    return math.exp(lnK(T25) - 1000 * ammonia_heat(T25) / R * (1 / T - 1 / T25))


def gibbs(T):
    return -R * T * lnK(T) / 1000


def entropy(T):
    return 1000 * (ammonia_heat(T) - gibbs(T)) / T


def amounts(x, start):
    n, h, a, i = start
    return n - x, h - 3 * x, a + 2 * x, i


def lnQ(x, start, p, real=None):
    """ln Q of the mixture after the extent x at the pressure p; real is the temperature for Peng and Robinson."""
    n, h, a, i = amounts(x, start)
    t = n + h + a + i
    q = 2 * math.log(a / t) - math.log(n / t) - 3 * math.log(h / t) - 2 * math.log(p)
    return q + (lnphis(x, start, p, real) if real else 0.0)


def phis(x, start, p, T):
    n, h, a, i = amounts(x, start)
    t = n + h + a + i
    return blend({g: v / t for g, v in (("N2", n), ("H2", h), ("NH3", a)) if v > 0} if not i else
                 {"N2": n / t, "H2": h / t, "NH3": a / t, ARG: i / t}, T, p)[1]


ARG = (150.687, 48.63, 0.0, -0.00219)           # argon as a tuple of _p3_08: K, bar, not used, acentric factor (WebBook)


def lnphis(x, start, p, T):
    f = phis(x, start, p, T)
    return 2 * math.log(f["NH3"]) - math.log(f["N2"]) - 3 * math.log(f["H2"])


def settle(n, h, a, i, T, p, real=False, shift=0.0, k=None):
    """The extent at balance, by halves, at constant T and p."""
    s, goal = (n, h, a, i), lnK(T, shift) if k is None else math.log(k)
    lo, hi = -a / 2, min(n, h / 3)
    e = (hi - lo) * 1e-12
    lo, hi = lo + e, hi - e
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if lnQ(m, s, p, T if real else None) < goal else (lo, m)
    return (lo + hi) / 2


def settle_v(n, h, a, i, T, V, k=None):
    """The extent at constant volume V in litres, ideal gases."""
    s, goal = (n, h, a, i), lnK(T) if k is None else math.log(k)
    lo, hi = -a / 2, min(n, h / 3)
    e = (hi - lo) * 1e-12
    lo, hi = lo + e, hi - e
    for _ in range(60):
        m = (lo + hi) / 2
        t = sum(amounts(m, s))
        lo, hi = (m, hi) if lnQ(m, s, t * R * T / 100 / V) < goal else (lo, m)
    return (lo + hi) / 2


def share(T, p, real=False, start=FEED, shift=0.0, k=None):
    """The mole fraction of ammonia at balance."""
    x = settle(*start, T, p, real, shift, k)
    n = amounts(x, start)
    return n[2] / sum(n)


def points():
    """The 28 points of 1923: (temperature in °C, pressure in atm, percent of ammonia)."""
    with open("data/P2/larson-dodge-1923/extract/table-1.csv", encoding="utf-8") as f:
        return [(int(r["T_C"]), int(r["p_atm"]), float(r["percent_NH3"])) for r in csv.DictReader(f)]


def misses(shift=0.0, real=True):
    """Computed over measured less 1, in percent, for the 28 points with the gas of 1923."""
    return [100 * (100 * share(t + 273.15, p * ATM, real, GAS23, shift) / y - 1) for t, p, y in points()]


def best(real=True):
    """The shift of the heat of formation with the smallest sum of the squares of the misses."""
    lo, hi, g = -0.5, 1.2, (math.sqrt(5) - 1) / 2
    f = lambda s: sum(m * m for m in misses(s, real))
    a, b = hi - g * (hi - lo), lo + g * (hi - lo)
    fa, fb = f(a), f(b)
    while hi - lo > 1e-3:
        if fa < fb:
            hi, b, fb = b, a, fa
            a = hi - g * (hi - lo); fa = f(a)
        else:
            lo, a, fa = a, b, fb
            b = lo + g * (hi - lo); fb = f(b)
    return (lo + hi) / 2


def valley(x, T, p):
    """The Gibbs energy in kJ of the mixture from one mole of N2 and three moles of H2 after the extent x, from the start."""
    def part(n):
        s = sum(n)
        return sum(v * math.log(v / s * p) for v in n if v > 0)
    return x * gibbs(T) + R * T / 1000 * (part(amounts(x, FEED)) - part(FEED))


def rect(c, x0, y0, x1, y1, fill, colour="ink", width=0.7, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=fill, color=colour, width=width, dash=dash)


def note(c, p, q, text, pos="right", colour="ink"):
    """Words at q with a thin line to the point p."""
    c.segment(q, p, color="muted", width=0.6)
    words(c, q, text, pos=pos, color=colour, gap=1.5)


def gauge(c, x, y, r, share, text=""):
    """A round gauge with its needle at a share of the scale."""
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    for k in range(7):
        a = math.radians(225 - 45 * k)
        c.segment((x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), width=0.6)
    a = math.radians(225 - 270 * share)
    c.arrow((x, y), (x + 0.75 * r * math.cos(a), y + 0.75 * r * math.sin(a)), color=ROSE, width=1.1)
    if text:
        words(c, (x, y + r), text, pos="above", gap=2)


__all__ = ["AMMO", "ARGON", "ATM", "CP", "FEED", "GAS23", "GOLD", "GREY", "HF", "HOT", "HYDRO", "K", "K_flat", "LEAF", "NITRO", "PLUM", "R", "ROSE",
           "SHIFT", "SKY", "STOCK", "T25", "WARM", "ammonia_heat", "amounts", "best", "cross", "dot", "entropy", "formed", "gauge", "gibbs", "grid",
           "lines", "lnK", "lnQ", "lnphis", "minus", "misses", "note", "page", "ph", "phis", "points", "rect", "settle", "settle_v", "share",
           "signed", "tint", "valley", "words"]
