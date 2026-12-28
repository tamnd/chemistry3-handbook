"""Shared by the figures of Chapter 12 of P9: the sunlight on its way down as a calculation, a colour for a wavelength that no eye sees, a ball
for an atom, ozone and its pieces.

The calculation is that of the chapter. The sunlight and the shadows (cross sections) of O2 and O3 are the bands of data/E2/ozone-light, the ozone
is its profile, and the air is the U.S. Standard Atmosphere (`standard_air` of _e2_04). Only oxygen and ozone take light, and nothing is thrown
aside. The yield of the excited atom at 298 K is the table of JPL 97-4.
"""

import csv
import math
import os

import numpy as np
from _p9_mea import FILL, GREY, INK, STAR, star, tint, words

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "E2", "ozone-light", "extract")
DU = 2.687e16                            # molecules over one square centimetre
OXY, OZO, NIT, WAT = "#0E7490", "#6D28D9", "#64748B", "#1D4ED8"    # the gases in all figures of the chapter

KB, G0, MASS, RG, EARTH = 1.380649e-23, 9.80665, 0.0289644, 8.31432, 6356.766
SLOPES = ((0, -6.5), (11, 0.0), (20, 1.0), (32, 2.8), (47, 0.0), (51, -2.8), (71, -2.0), (84.852, 0.0))


def table(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as h:
        return list(csv.DictReader(h))


BANDS = table("light.csv")
COLUMN = {key: np.array([float(r[key] or 0) for r in BANDS]) for key in ("from_nm", "to_nm", "sun_photons_per_cm2_s", "O2_cm2", "O3_273K_cm2")}
A, B, SUN, S2, S3 = COLUMN.values()
MID = (A + B) / 2
PROFILE = table("profile.csv")
Z = np.array([float(r["height_km"]) for r in PROFILE])
OZONE = np.array([float(r["ozone_per_m3"]) * 1e-6 for r in PROFILE])


def standard_air(z):
    """The temperature in K and the pressure in Pa of the standard atmosphere at the height z in km, up to 84 km."""
    h, t, p = EARTH * z / (EARTH + z), 288.15, 101325.0
    for (base, slope), (top, _) in zip(SLOPES, SLOPES[1:], strict=False):
        d = min(h, top) - base
        if d <= 0:
            break
        if slope:
            p *= (t / (t + slope * d)) ** (G0 * MASS * 1000 / (RG * slope))
            t += slope * d
        else:
            p *= math.exp(-G0 * MASS * d * 1000 / (RG * t))
    return t, p


def above(z):
    """The ozone molecules above the height z in km, for each square centimetre."""
    h = np.linspace(z, 75, 3000)
    return float(np.trapezoid(np.interp(h, Z, OZONE, left=OZONE[0], right=0), h) * 1e5)


def oxygen(z):
    """The oxygen molecules above the height z in km, for each square centimetre."""
    return 0.2095 * standard_air(z)[1] / (MASS / 6.02214e23 * G0) * 1e-4


def shadow(nm, s):
    """The cross section at one wavelength: a straight line between the bands, on a scale by powers of ten."""
    m = s > 0
    return math.exp(np.interp(nm, MID[m], np.log(s[m]), left=-200, right=-200))


HEIGHTS = np.arange(0, 75.01, 0.5)
UP = np.array([above(z) for z in HEIGHTS])
UP2 = np.array([oxygen(z) for z in HEIGHTS])


def depth(nm, ozone=1.0):
    """sigma N of a colour at each of HEIGHTS, with the Sun straight above."""
    return shadow(nm, S3) * UP * ozone + (shadow(nm, S2) if nm < 244 else 0) * UP2


def floor(nm, ozone=1.0):
    """The height in km where sigma N is 1, or None."""
    d = depth(nm, ozone)
    return None if d[0] < 1 else float(np.interp(-1, -d, HEIGHTS))


def light(z, ozone=1.0):
    """The photons of each band that are left at the height z in km."""
    return SUN * np.exp(-(S3 * above(z) * ozone + S2 * oxygen(z)))


YIELD = {305: (0.96, 5.659), 306: (0.96, 16.56), 307: (1, 47.61), 308: (1.09, 114.2), 309: (1.32, 230.1), 310: (1.8, 392.1), 311: (2.78, 586.9), 312: (4.63, 793.3),
         313: (7.8, 981.7), 314: (12.6, 1139), 315: (16.7, 1225), 316: (19.4, 1300), 317: (17.1, 1295), 318: (20.7, 1365), 319: (17.2, 1282), 320: (16.3, 1534),
         321: (7.59, 1395), 322: (10.9, 1728), 323: (13.6, 1701), 324: (10.2, 1657), 325: (11.2, 2065)}


def star_yield(nm, t=298.0):
    """The share of the broken ozone molecules that give an excited atom."""
    if nm < 305:
        return 0.95 if nm >= 290 else 0.9
    if nm >= 326:
        return 0.0
    y = {k: a * math.exp(-b / t) for k, (a, b) in YIELD.items()}
    k = int(nm)
    return y[k] + (nm - k) * (y[k + 1] - y[k]) if k < 325 else y[325] * (326 - nm)


PHI = np.array([star_yield(x) for x in MID])


def uv(nm):
    """A colour for ultraviolet light, which no eye sees. It is a sign that goes from dark blue at 200 nm to rose at 340 nm."""
    marks = ((200, (0x1E, 0x3A, 0x5F)), (250, (0x3B, 0x2A, 0x9E)), (280, (0x6D, 0x28, 0xD9)), (300, (0xA2, 0x1C, 0xAF)), (315, (0xC0, 0x26, 0x6F)), (340, (0xC2, 0x5A, 0x6A)))
    nm = min(max(nm, marks[0][0]), marks[-1][0])
    for (a, p), (b, q) in zip(marks, marks[1:], strict=False):
        if nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q, strict=True))
    return "#000000"


def ten(k):
    """A power of ten as the word of a tick."""
    return f"$10^{{{k:.0f}}}$" if k else "1"


OXYGEN = "#C2410C"


def atom(c, x, y, r=0.26, name="", excited=False, color=OXYGEN):
    """An atom as a ball. An excited one has a star in it."""
    c.circle((x, y), r, color=INK, fill=tint(color, 0.55), width=0.9, layer=FILL)
    if excited:
        star(c, x, y, 0.8 * r, STAR)
    if name:
        words(c, x, y - r - 0.27, name)


def pair(c, x, y, r=0.26, name="", color=OXYGEN, turn=0.0):
    """A molecule of two equal atoms, O2 or N2."""
    u, v = 0.68 * r * math.cos(turn), 0.68 * r * math.sin(turn)
    for s in (-1, 1):
        c.circle((x + s * u, y + s * v), r, color=INK, fill=tint(color, 0.55), width=0.9, layer=FILL)
    if name:
        words(c, x, y - 1.4 * r - 0.27, name)


def bent(c, x, y, r=0.26, name="", ends=None, middle=OXYGEN, up=True, small=1.0):
    """A bent molecule of three atoms with its middle atom at (x, y): O3, or H2O with small ends."""
    s = 1 if up else -1
    for k in (-1, 1):
        c.circle((x + k * 1.25 * r, y - s * 0.75 * r), small * r, color=INK, fill=tint(ends or middle, 0.55), width=0.9, layer=FILL)
    c.circle((x, y), r, color=INK, fill=tint(middle, 0.55), width=0.9, layer=FILL)
    if name:
        words(c, x, y - 1.75 * r - 0.3, name)


def water(c, x, y, r=0.26, name=""):
    bent(c, x, y, r, name, ends="#FFFFFF", small=0.66)


def hydroxyl(c, x, y, r=0.26, name=""):
    c.circle((x + 1.1 * r, y), 0.66 * r, color=INK, fill="#FFFFFF", width=0.9, layer=FILL)
    c.circle((x, y), r, color=INK, fill=tint(OXYGEN, 0.55), width=0.9, layer=FILL)
    if name:
        words(c, x + 0.3 * r, y - r - 0.27, name)


__all__ = ["DU", "GREY", "HEIGHTS", "MID", "NIT", "OXY", "OXYGEN", "OZO", "OZONE", "PHI", "S2", "S3", "SUN", "UP", "UP2", "WAT", "A", "B", "Z", "above", "atom", "bent", "depth", "floor",
           "hydroxyl", "light", "oxygen", "pair", "shadow", "standard_air", "star_yield", "ten", "uv", "water"]
