"""Shared by the figures of E3, Chapter 1: the numbers of the foods, the formulas, molecules of water and sugar, and the scale of water activity."""

import math

from _e3 import coil, drop, hexagon, zigzag
from _e3_numbers import gab, norrish
from _e3_plot import *
from _e3_plot import BACK, FILL, FINE, INK, SUGAR, WATER, tint, words

PURE = 3.17                                # kPa, the vapour pressure of water at 25 °C (nistwatervapour2026)
SALT = 0.753                               # water activity over a saturated solution of table salt at 25 °C (kashiwakura2024)
SUCROSE, WATER_MASS = 342.30, 18.015       # g/mol
ICE = "#DBEAFE"


def syrup(sugar, water):
    """The mole fraction of water in a mixture of sucrose and water, both in g."""
    n, s = water / WATER_MASS, sugar / SUCROSE
    return n / (n + s)


def liquid(t, sugar=20.0, water=62.0):
    """The water in g that is still liquid at t °C, from the simple law of the freezing point with 1.86 K kg/mol."""
    return min(water, 1000 * 1.86 * sugar / SUCROSE / -t) if t < 0 else water


def glass(w, dry=368.6, k=7.4, water=136.0):
    """The glass transition in °C of maltose with the mass fraction w of water, by the equation of Gordon and Taylor (kashiwakura2024)."""
    return ((1 - w) * dry + k * w * water) / (1 - w + k * w) - 273.15


def disc(c, x, y, r=0.13, color=WATER, k=0.45, width=0.7):
    """A molecule of water, seen as one ball."""
    c.circle((x, y), r, color=color, fill=tint(color, k), width=width)


def sweet(c, x, y, r=0.27, k=0.55):
    """A molecule of sugar as a ring, larger than one of water."""
    hexagon(c, x, y, r, fill=tint(SUGAR, k), width=0.9)


def place(rng, frame, radii, gap=0.05, keep=lambda u, v: True):
    """Places for balls with these radii in the frame (x0, y0, x1, y1), none nearer to another than gap. The gap shrinks when there is no room."""
    x0, y0, x1, y1 = frame
    while True:
        done = []
        for r in radii:
            for _ in range(3000):
                u, v = rng.uniform(x0 + r, x1 - r), rng.uniform(y0 + r, y1 - r)
                if keep(u, v) and all(math.hypot(u - p, v - q) > r + s + gap for p, q, s in done):
                    done.append((u, v, r))
                    break
            else:
                break
        if len(done) == len(radii):
            return done
        gap = 0.8 * gap - 0.005


def cell(c, x, y, a, b, k=0.35, wall=True, color="#4D7C0F", spots=()):
    """A cell with its wall (half axes a and b) and its inside; k is how far the inside has drawn back from the wall."""
    ring = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(0, 360, 6)]
    if wall:
        c.polygon([(x + a * u, y + b * v) for u, v in ring], color=color, fill="white", width=1.6, layer=FILL)
    c.polygon([(x + (1 - k) * a * u, y + (1 - k) * b * v) for u, v in ring], color=color, fill=tint(color, 0.7), width=0.9)
    for u, v in spots:
        disc(c, x + (1 - k) * a * u, y + (1 - k) * b * v, 0.08)


def ruler(c, x0, x1, y, low=0.5, high=1.0, step=0.1):
    """A lying scale of water activity from low (left) to high (right). Gives the function for the place of a value."""
    at = lambda a: x0 + (a - low) / (high - low) * (x1 - x0)
    n = 60
    for k in range(n):
        u = x0 + (x1 - x0) * k / n
        c.polygon([(u, y - 0.13), (u + (x1 - x0) / n, y - 0.13), (u + (x1 - x0) / n, y + 0.13), (u, y + 0.13)], fill=tint(WATER, 0.95 - 0.7 * k / n), color=None, layer=BACK)
    c.polygon([(x0, y - 0.13), (x1, y - 0.13), (x1, y + 0.13), (x0, y + 0.13)], color=INK, width=0.9)
    a = low
    while a < high + 1e-9:
        c.segment((at(a), y - 0.13), (at(a), y - 0.24), color=INK, width=0.8)
        words(c, at(a), y - 0.47, f"{a:.1f}", size=FINE)
        a += step
    return at


__all__ = [n for n in dir() if not n.startswith("_")] + ["coil", "drop", "gab", "norrish", "zigzag"]
