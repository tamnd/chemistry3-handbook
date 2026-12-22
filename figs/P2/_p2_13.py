"""Shared by the figures of P2, Chapter 13: the colours, the glass with its shell, the data and the equilibria of sea water.

The constants are those of the Guide to Best Practices for Ocean CO2 Measurements (dickson2007, chapter 5): Weiss for the
gas, Lueker and others for the two steps of carbon dioxide, Dickson for boric acid, Millero for water; aragonite after Mucci
as jiang2015 prints it. The check values that the guide prints are tested here, and so is each number that the text gives.
"""

import csv
import math
import os

from chb.figlib import BACK, tint

GAS = "#1D4ED8"          # carbon dioxide, blue
BICARB = "#3F7D20"       # hydrogencarbonate, green
CARB = "#B45309"         # carbonate, orange
BORATE = "#86198F"       # borate, violet
PLUS = "#4C7391"         # ions with a plus charge, grey-blue
MARK = "#0F6868"         # a line that is not a substance
ACID = "#BE123C"         # what an acid would do, red
WATER = "#4C7391"        # water
SHELL = "#B98A5E"        # the shell

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def table(folder, name):
    with open(os.path.join(ROOT, "data", "P2", folder, "extract", name), encoding="utf-8") as file:
        return list(csv.DictReader(file))


# ------------------------------------------------------------------------------- the equilibria, in mol for a kg of sea water
def constants(t, s):
    """K0, K1, K2, KB, KW and the total boron at t degrees and salinity s, on the total scale of pH."""
    T, r = t + 273.15, math.sqrt(s)
    ln, h = math.log(T), T / 100
    k0 = math.exp(93.4517 / h - 60.2409 + 23.3585 * math.log(h) + s * (0.023517 - 0.023656 * h + 0.0047036 * h * h))
    k1 = 10 ** (-3633.86 / T + 61.2172 - 9.67770 * ln + 0.011555 * s - 0.0001152 * s * s)
    k2 = 10 ** (-471.78 / T - 25.9290 + 3.16967 * ln + 0.01781 * s - 0.0001122 * s * s)
    kb = math.exp((-8966.90 - 2890.53 * r - 77.942 * s + 1.728 * s ** 1.5 - 0.0996 * s * s) / T + 148.0248 + 137.1942 * r
                  + 1.62142 * s + (-24.4344 - 25.085 * r - 0.2474 * s) * ln + 0.053105 * r * T)
    kw = math.exp(-13847.26 / T + 148.9652 - 23.6521 * ln + (118.67 / T - 5.977 + 1.0495 * ln) * r - 0.01615 * s)
    return k0, k1, k2, kb, kw, 0.000232 / 10.811 * s / 1.80655


def close(a, b, digits):
    return abs(a - b) <= 0.51 * 10 ** -digits


_K = constants(25, 35)
assert close(math.log(_K[0]), -3.5617, 4) and close(math.log10(_K[1]), -5.8472, 4) and close(math.log10(_K[2]), -8.9660, 4)
assert close(math.log(_K[3]), -19.7964, 4) and close(math.log(_K[4]), -30.434, 3)


def borate(h, k):
    return k[5] * k[3] / (k[3] + h)


def charge(h, c, k):
    """The alkalinity that total carbon c would have when the concentration of H+ is h."""
    d = h * h + k[1] * h + k[1] * k[2]
    return c * (k[1] * h + 2 * k[1] * k[2]) / d + borate(h, k) + k[4] / h - h


def find_ph(a, c, k, steps=60):
    lo, hi = 2.0, 12.0
    for _ in range(steps):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if charge(10 ** -mid, c, k) < a else (lo, mid)
    return (lo + hi) / 2


def shares(ph, k):
    """The parts of the carbon that are CO2, HCO3- and CO3^2-."""
    h = 10 ** -ph
    d = h * h + k[1] * h + k[1] * k[2]
    return h * h / d, k[1] * h / d, k[1] * k[2] / d


def under_air(a, p, k):
    """pH and total carbon when water of alkalinity a stands under CO2 of p atm for a long time."""
    co2, lo, hi = k[0] * p, 2.0, 12.0
    for _ in range(60):
        mid = (lo + hi) / 2
        h = 10 ** -mid
        have = co2 * k[1] / h + 2 * co2 * k[1] * k[2] / h ** 2 + borate(h, k) + k[4] / h - h
        lo, hi = (mid, hi) if have < a else (lo, mid)
    h = 10 ** -lo
    return lo, co2 * (1 + k[1] / h + k[1] * k[2] / h ** 2)


def aragonite(t, s):
    T = t + 273.15
    return 10 ** (-171.945 - 0.077993 * T + 2903.293 / T + 71.595 * math.log10(T)
                  + (-0.068393 + 0.0017276 * T + 88.135 / T) * math.sqrt(s) - 0.10018 * s + 0.0059415 * s ** 1.5)


def calcium(s):
    return 293.86e-6 * s


def omega(carbonate, t, s):
    return calcium(s) * carbonate / aragonite(t, s)


# ------------------------------------------------------------------------------------------------ the record of Hawaii
HOT = table("hot-carbon", "surface.csv")
YEARS = [float(r["year"]) for r in HOT]


def column(name):
    return [float(r[name]) for r in HOT]


def line(xs, ys):
    """Slope, height at x = 0, standard error of the slope, and what is left over."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    rest = [y - my - slope * (x - mx) for x, y in zip(xs, ys)]
    return slope, my - slope * mx, math.sqrt(sum(e * e for e in rest) / (n - 2) / sxx), rest


# the mean water of the first ten and of the last ten cruises: temperature, salinity, total carbon, alkalinity
FIRST, LAST = ([sum(float(r[q]) for r in part) / 10 for q in ("temperature_c", "salinity", "total_carbon", "alkalinity")]
               for part in (HOT[:10], HOT[-10:]))
for _w, _ph, _c, _o in ((FIRST, 8.111, 239.4, 3.80), (LAST, 8.038, 215.4, 3.43)):
    _k = constants(*_w[:2])
    _p = find_ph(_w[3] * 1e-6, _w[2] * 1e-6, _k)
    _q = shares(_p, _k)[2] * _w[2]
    assert close(_p, _ph, 3) and close(_q, _c, 1) and close(omega(_q * 1e-6, *_w[:2]), _o, 2)


# ----------------------------------------------------------------------------------------------- things to draw, in cm
def fan(x, y, r, t):
    """A point of the edge of the shell with its hinge at (x, y): t runs from -1 to 1."""
    a = math.radians(90 - 68 * t)
    q = r * (1 + 0.035 * math.cos(math.pi * 9 * t))
    return x + q * math.cos(a), y + 0.12 * r + q * math.sin(a) * 0.92


def shell(c, x, y, r, pits=0, colour=SHELL):
    """A small shell with ribs, seen from outside, with its hinge at (x, y). pits is how much of it has gone, 0 to 1."""
    edge = [fan(x, y, r, -1 + k / 45) for k in range(91)]
    hinge = [(x + 0.2 * r, y), (x - 0.2 * r, y)]
    c.path([*edge, *hinge], closed=True, color=colour, width=1.0, fill=tint(colour, 0.72 + 0.12 * pits))
    for k in range(-4, 5):
        far = fan(x, y, r * (0.97 - 0.12 * pits), k / 4.5)
        c.segment((x + 0.035 * r * k, y + 0.1 * r), far, color=colour, width=0.6)
    for j in (0.45, 0.72):
        c.path([fan(x, y, r * j, -0.95 + 1.9 * k / 40) for k in range(41)], color=colour, width=0.4)
    for t, q, size in ((-0.5, 0.75, 0.09), (0.2, 0.55, 0.07), (0.62, 0.8, 0.1), (-0.1, 0.85, 0.08), (0.45, 0.42, 0.06),
                       (-0.72, 0.5, 0.06), (0.85, 0.6, 0.06))[:round(7 * pits)]:
        px, py = fan(x, y, r * q, t)
        c.circle((px, py), size * r, n=20, color=colour, width=0.7, fill="white")


def tumbler(c, x, y, w=1.7, h=2.3, level=0.72):
    """A glass of sea water with the middle of its foot at (x, y). Gives the height of the water."""
    a, b, top = x - w / 2, x + w / 2, y + level * h
    c.path([(a, y), (b, y), (b, top), (a, top)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    c.segment((a, top), (b, top), color=WATER, width=0.8)
    c.path([(a - 0.05, y + h + 0.03), (a, y + h - 0.05), (a, y), (b, y), (b, y + h - 0.05), (b + 0.05, y + h + 0.03)], width=1.1)
    return top


def bar(c, x0, y0, x1, y1, colour, k=0.45, words="", size="", math=True, text="ink"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.4, fill=tint(colour, k))
    if words:
        (c.label if math else c.text)(((x0 + x1) / 2, (y0 + y1) / 2), words, pos="center", color=text, **({"size": size} if size else {}))


# ------------------------------------------------------------------------------------------- the deep sea, after orr2015
PRESSED = {1: (-25.5, 0.1271, 0, -3.08e-3, 0.877e-4), 2: (-15.82, -0.0219, 0, 1.13e-3, -1.475e-4),
           3: (-29.48, 0.1622, -2.608e-3, -2.84e-3, 0), 4: (-20.02, 0.1119, -1.409e-3, -5.13e-3, 0.794e-4),
           "aragonite": (-45.96, 0.5304, 0, -11.76e-3, 3.692e-4)}


def pressed(name, t, bar_):
    """The factor by which a constant grows under a pressure of bar_ above that of the air."""
    a0, a1, a2, b0, b1 = PRESSED[name]
    return math.exp((-(a0 + a1 * t + a2 * t * t) * bar_ + 0.5 * (b0 + b1 * t) * bar_ ** 2) / (83.14 * (t + 273.15)))


def deep():
    """Pressure in dbar, pH, carbonate in umol/kg and saturation of aragonite for the 15 bottles of cruise 348."""
    out = []
    for r in table("hot-carbon", "profile.csv"):
        p, t, s, c, a = (float(r[n]) for n in ("pressure_dbar", "temperature_c", "salinity", "total_carbon", "alkalinity"))
        k = [v * (pressed(i, t, p / 10) if i in PRESSED else 1) for i, v in enumerate(constants(t, s))]
        h = find_ph(a * 1e-6, c * 1e-6, k)
        y = shares(h, k)[2] * c
        out.append((p, h, y, omega(y * 1e-6, t, s) / pressed("aragonite", t, p / 10)))
    return out
