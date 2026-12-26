"""Shared by the figures of E2, Chapter 4: the four reactions of Chapman as a calculation, molecules as balls, a round with a helper,
a photon, and the rows of the data of the ozone.

The calculation is that of ex:ozn-chapman. The light of the sun and the cross sections are data/E2/ozone-light, the rate constants
those of its rates.csv. The light comes down through the standard atmosphere slice by slice, and oxygen and ozone take their part of
it. In each slice the ozone is that of eq:ozn-ratio, with the light that the slices above have left.
"""

import functools
import itertools
import math

import numpy as np
from _e2_03 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    bubble,
    card,
    ch,
    cloud,
    figure,
    flow,
    ground,
    hollow_way,
    house,
    lines,
    mix,
    page,
    person,
    room,
    rows,
    sun,
    ten,
    tint,
    way,
    words,
)

COLOURS = "real"
LIGHT = "#6D28D9"                          # ultraviolet light
HELPER = "#15803D"                         # chlorine and its oxide in words
DU = 2.687e16                              # molecules over one square centimetre

# ------------------------------------------------------------------------------------------------ the four reactions
KB, G0, MASS, RG, EARTH = 1.380649e-23, 9.80665, 0.0289644, 8.31432, 6356.766
SLOPES = ((0, -6.5), (11, 0.0), (20, 1.0), (32, 2.8), (47, 0.0), (51, -2.8), (71, -2.0), (84.852, 0.0))


def standard_air(z):
    """The temperature in K and the pressure in Pa of the standard atmosphere at the height z in km, up to 84 km."""
    h, t, p = EARTH * z / (EARTH + z), 288.15, 101325.0
    for (base, slope), (top, _) in itertools.pairwise(SLOPES):
        d = min(h, top) - base
        if d <= 0:
            break
        if slope:
            p *= (t / (t + slope * d)) ** (G0 * MASS * 1000 / (RG * slope))
            t += slope * d
        else:
            p *= math.exp(-G0 * MASS * d * 1000 / (RG * t))
    return t, p


@functools.cache
def light():
    r = rows("E2/ozone-light/extract/light.csv")
    number = lambda key: np.array([float(x[key] or 0) for x in r])
    warm, cold = number("O3_273K_cm2"), number("O3_203K_cm2")
    return number("from_nm"), number("to_nm"), number("sun_photons_per_cm2_s"), number("O2_cm2"), np.where(cold > 0, cold, warm), warm


@functools.cache
def chapman(high=None, hard=1.0, step=0.2, top=80):
    """The layer of the four reactions over the equator, from the top down. high is the height of the sun over the horizon in degrees; without
    it the light is the mean over a day at the equinox. hard multiplies the light below 242 nm. Gives the columns z in km, ozone in 1/cm3,
    air in 1/cm3, J1, J3, k2, k4, ozone column in DU."""
    a, b, sunlight, s2, cold, warm = light()
    sunlight = np.where((a + b) / 2 < 242, hard * sunlight, sunlight)
    if high is None:
        hours = (np.arange(48) + 0.5) / 48 * math.pi
        mu, share = np.cos(hours), 1 / 48
        mu = mu[mu > 0.02]
    else:
        mu, share = np.array([math.sin(math.radians(high))]), 1.0
    out, o2_above, o3_above, n = [], 0.0, 0.0, 1e6
    for k, z in enumerate(np.arange(top, -step / 2, -step)):
        t, p = standard_air(z)
        air = p / (KB * t) * 1e-6
        o2 = 0.2095 * air
        s3 = cold + np.clip((t - 203) / 70, 0, 1) * (warm - cold)
        o2_above += o2 * step * 1e5 if k else 0.2095 * p / (MASS / 6.02214e23 * G0) * 1e-4
        k2, k4 = 6.0e-34 * (t / 300) ** -2.3, 8.0e-12 * math.exp(-2060 / t)
        for _ in range(60):
            left = sunlight * np.exp(-(s2 * o2_above + s3 * (o3_above + n * step * 1e5 / 2))[None, :] / mu[:, None])
            j1, j3 = (left @ s2).sum() * share, (left @ s3).sum() * share
            new = o2 * math.sqrt(j1 * k2 * air / (j3 * k4))
            if abs(new - n) < 1e-4 * n:
                break
            n = (n + new) / 2
        n = new
        o3_above += n * step * 1e5
        out.append((z, n, air, j1, j3, k2, k4, o3_above / DU))
    return np.array(out)


def at_height(x, z):
    """The row of a calculated layer at the height z."""
    return x[int(np.argmin(np.abs(x[:, 0] - z)))]


# ------------------------------------------------------------------------------------------------ molecules
D = 0.78
SHAPES = {
    "ClONO2": [("N", 0, 0), ("O", 0, -D), ("O", D * math.cos(math.radians(30)), D * 0.5), ("O", -D * math.cos(math.radians(30)), D * 0.5),
               ("Cl", -2 * D * math.cos(math.radians(30)), 0)],
    "HNO3": [("N", 0, 0), ("O", 0, -D), ("O", D * math.cos(math.radians(30)), D * 0.5), ("O", -D * math.cos(math.radians(30)), D * 0.5),
             ("H", -D * math.cos(math.radians(30)) - 0.6, D * 0.25)],
    "Cl2O2": [("Cl", -1.5 * D * 0.95, 0.35), ("O", -0.5 * D, -0.1), ("O", 0.5 * D, 0.1), ("Cl", 1.5 * D * 0.95, -0.35)],
    "HO2": [("H", -1.05, 0.0), ("O", -0.39, 0.2), ("O", 0.39, -0.1)],
}
TEX = {"O": "O", "O2": "O$_2$", "O3": "O$_3$", "M": "M", "Cl": "Cl", "ClO": "ClO", "Cl2": "Cl$_2$", "HCl": "HCl", "ClONO2": "ClONO$_2$", "HNO3": "HNO$_3$", "NO": "NO",
       "NO2": "NO$_2$", "OH": "OH", "HO2": "HO$_2$", "Br": "Br", "BrO": "BrO", "Cl2O2": "Cl$_2$O$_2$"}


def ball(c, x, y, species, r=0.26, turn=0.0, name=False, down=0.72, color=INK):
    """One molecule at (x, y), as balls, with its formula under it. M is a grey ball with its letter."""
    if species == "M":
        c.circle((x, y), 1.25 * r, fill="#D1D5DB", color=INK, width=0.8)
        words(c, x, y, "M", size=FINE)
    else:
        ch.molecule(c, (x, y), species, r=r, turn=turn, show="none", shapes=SHAPES)
    if name and species != "M":
        words(c, x, y - down, TEX[species], color)


def photon(c, p, q, color=LIGHT, width=1.3, waves=3, high=0.1):
    """A wavy arrow from p to q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    body = 1 - 0.24 / n
    pts = [(p[0] + dx * body * t / 48 - high * math.sin(2 * math.pi * waves * t / 48) * dy / n, p[1] + dy * body * t / 48 + high * math.sin(2 * math.pi * waves * t / 48) * dx / n)
           for t in range(49)]
    c.path(pts, color=color, width=width)
    u, v = (dx / n, dy / n), (-dy / n, dx / n)
    base = (q[0] - 0.24 * u[0], q[1] - 0.24 * u[1])
    c.polygon([q, (base[0] + 0.1 * v[0], base[1] + 0.1 * v[1]), (base[0] - 0.1 * v[0], base[1] - 0.1 * v[1])], color=color, fill=color, width=0.6)


def half_ring(c, x, y, r, start, end, color=HELPER, width=1.8):
    """An arc round (x, y) from the angle start to the angle end, clockwise when end is smaller, with a head."""
    a = np.radians(np.linspace(start, end, 40))
    pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    s = 1 if end > start else -1
    tip, t = pts[-1], a[-1]
    d = (-s * math.sin(t), s * math.cos(t))
    back = (tip[0] - 0.24 * d[0], tip[1] - 0.24 * d[1])
    n = (-d[1], d[0])
    c.path([p for p in pts if math.hypot(p[0] - tip[0], p[1] - tip[1]) > 0.2], color=color, width=width)
    c.polygon([tip, (back[0] + 0.12 * n[0], back[1] + 0.12 * n[1]), (back[0] - 0.12 * n[0], back[1] - 0.12 * n[1])], color=color, fill=color, width=0.6)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "DU", "FILL", "FINE", "FULL", "GREY", "HELPER", "INK", "LIFE", "LIGHT", "SHAPES", "SOIL", "STUFF", "TEX", "WATER",
           "Ladder", "Plot", "at_height", "ball", "bubble", "card", "ch", "chapman", "cloud", "figure", "flow", "ground", "half_ring", "hollow_way", "house", "light",
           "lines", "math", "mix", "np", "page", "person", "photon", "room", "rows", "standard_air", "sun", "ten", "tint", "way", "words"]
