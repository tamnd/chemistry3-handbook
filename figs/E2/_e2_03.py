"""Shared by the figures of E2, Chapter 3: the air that thins with height, a column of it, molecules in the air, and small drawings.

The barometric law is `law`, with the scale height of the text, 7.5 km. The standard atmosphere is computed from its own
definition, the layers with a fixed change of the temperature (NOAA and others 1976, refs/noaa1976.yaml).
"""

import csv

from _e2_01 import (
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
    Plot,
    card,
    drop,
    figure,
    flow,
    ground,
    house,
    lines,
    math,
    np,
    page,
    sign,
    tap,
    tint,
    tub,
    way,
    words,
)
from _e2_02 import Ladder, bubble, cloud, person, room, rows, spread, sun, ten
from chb.figlib import chem as ch

H = 7.5                                   # km, the scale height of the text, for 255 K
G, M, R = 9.81, 0.02897, 8.314            # N/kg, kg/mol, J/(mol K)
P0 = 1013.25                              # hPa
OXYGEN, NITROGEN = "#B91C1C", "#6D8FC7"   # dots: oxygen and nitrogen


def law(z, scale=H, p0=P0):
    """The pressure in hPa at the height z in km: eq:atm-barometer."""
    return p0 * np.exp(-np.asarray(z, float) / scale)


def scale_height(kelvin):
    """The scale height in km."""
    return R * kelvin / (M * G) / 1000


LAYERS = ((0, 288.15, -6.5), (11, 216.65, 0.0), (20, 216.65, 1.0), (32, 228.65, 2.8))      # from km, K at that height, K per km


def standard(z):
    """The temperature in K and the pressure in hPa of the standard atmosphere at the height z in km, up to 47 km."""
    p = P0
    for k, (base, t0, slope) in enumerate(LAYERS):
        top = min(z, LAYERS[k + 1][0]) if k + 1 < len(LAYERS) else z
        d = top - base
        t = t0 + slope * d
        p *= math.exp(-1000 * G * M / R * (d / t0 if slope == 0 else math.log(t / t0) / slope))
        if z <= base + d:
            return t, p
    raise ValueError(z)


def mix(color, k):
    """A hex colour with the share k of white, as a hex colour, for a helper that takes its own tint of it."""
    return "#" + "".join(f"{round(int(color[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


def air(c, x0, x1, y0, y1, per_km, scale=H, n=60, color=AIR, dark=0.72, layer=BACK):
    """A stripe of air from y0 to y1, as strong in colour as the air is dense. per_km: the centimetres of one kilometre."""
    for k in range(n):
        a, b = y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n
        z = ((a + b) / 2 - y0) / per_km
        c.polygon([(x0, a), (x1, a), (x1, y1), (x0, y1)], fill=tint(color, 1 - dark * math.exp(-z / scale)), color=None, layer=layer)      # up to the top, so that no seam shows


def sounding(name):
    """The rows of a balloon: height in km, temperature in degrees C, pressure in hPa, and the kind of the row."""
    with open(f"data/E2/balloon-soundings/extract/{name}.csv", encoding="utf-8", newline="") as f:
        out = [(float(r["height_m"]) / 1000, float(r["temperature_C"]) if r["temperature_C"] else None, float(r["pressure_hPa"]), r["kind"]) for r in csv.DictReader(f)]
    return out


# ------------------------------------------------------------------------------------------------ molecules and small drawings
def molecules(c, species, places, r=0.16, seed=1):
    """Molecules at places, each one turned by chance."""
    turn = np.random.default_rng(seed).uniform(0, 360, len(places))
    for p, a in zip(places, turn, strict=True):
        ch.molecule(c, tuple(p), species, r=r, turn=float(a), show="none")


def meadow(c, x0, x1, y, color="#65A30D"):
    """Ground with grass on it."""
    ground(c, x0, x1, y)
    for k in range(int((x1 - x0) / 0.22)):
        x = x0 + 0.12 + 0.22 * k
        c.segment((x, y), (x - 0.05, y + 0.16), color=color, width=0.9)
        c.segment((x, y), (x + 0.06, y + 0.2), color=color, width=0.9)


def plant(c, x, y, s=1.0, color=LIFE):
    """A plant with five leaves that stands on (x, y), about 2 s high."""
    c.path([(x, y), (x + 0.03 * s, y + 0.8 * s), (x, y + 1.6 * s)], color=color, width=1.8)
    for h, side, long in ((0.45, 1, 0.75), (0.7, -1, 0.8), (1.05, 1, 0.65), (1.25, -1, 0.6), (1.55, 0.35, 0.55)):
        leaf(c, x + 0.02 * s, y + h * s, long * s, 35 if side > 0 else 145, color) if abs(side) == 1 else leaf(c, x, y + h * s, long * s, 80, color)


def leaf(c, x, y, long, deg, color=LIFE, k=0.55):
    """A leaf that begins at (x, y)."""
    a = math.radians(deg)
    at = lambda u, v: (x + long * (u * math.cos(a) - v * math.sin(a)), y + long * (u * math.sin(a) + v * math.cos(a)))
    half = [(t / 14, 0.24 * math.sin(math.pi * t / 14) ** 0.9) for t in range(15)]
    c.polygon([at(u, v) for u, v in half] + [at(u, -v) for u, v in reversed(half)], color=color, fill=tint(color, k), width=1.0)
    c.segment(at(0, 0), at(0.85, 0), color=color, width=0.7)


def flame(c, x, y, s=0.3):
    """A small blue flame that stands on (x, y)."""
    out = [(-0.38, 0.0), (-0.45, 0.35), (-0.2, 0.75), (0.0, 1.25), (0.22, 0.75), (0.45, 0.35), (0.38, 0.0)]
    c.polygon([(x + a * s, y + b * s) for a, b in out], fill="#93C5FD", color="#1D4ED8", width=0.9)
    c.polygon([(x + 0.5 * a * s, y + 0.55 * b * s) for a, b in out], fill="white", color=None)


def car(c, x, y, w=1.6, color="#94A3B8"):
    """A small car that stands on (x, y), w wide and 0.42 w high."""
    r = 0.09 * w
    c.polygon([(x - 0.5 * w, y + r), (x + 0.5 * w, y + r), (x + 0.5 * w, y + 0.23 * w), (x + 0.3 * w, y + 0.26 * w), (x + 0.17 * w, y + 0.42 * w), (x - 0.24 * w, y + 0.42 * w),
               (x - 0.37 * w, y + 0.25 * w), (x - 0.5 * w, y + 0.22 * w)], fill=color, color=INK, width=0.8)
    c.polygon([(x + 0.23 * w, y + 0.26 * w), (x + 0.135 * w, y + 0.38 * w), (x - 0.2 * w, y + 0.38 * w), (x - 0.3 * w, y + 0.26 * w)], fill="white", color=INK, width=0.5)
    for k in (-0.28, 0.27):
        c.circle((x + k * w, y + r), r, fill=INK, color=INK, width=0.5)
        c.circle((x + k * w, y + r), 0.4 * r, fill="white", color=None)


def hollow_way(c, p, q, color=STUFF, width=1.6, **kw):
    """The arrow of a sink."""
    way(c, p, q, source=False, colour=color, width=width, **kw)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "FILL", "FINE", "FULL", "GREY", "INK", "LIFE", "NITROGEN", "OXYGEN", "P0", "SOIL", "STUFF", "WATER", "G", "H",
           "Ladder", "M", "Plot", "R", "air", "bubble", "car", "card", "ch", "cloud", "drop", "figure", "flame", "flow", "ground", "hollow_way", "house",
           "law", "leaf", "lines", "math", "meadow", "mix", "molecules", "np", "page", "person", "plant", "room", "rows", "scale_height", "sign", "sounding",
           "spread", "standard", "sun", "tap", "ten", "tint", "tub", "way", "words"]
