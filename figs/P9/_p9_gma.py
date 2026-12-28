"""Shared by the figures of Chapter 14 of P9: a leaf, the shares of a hundred, the way of an electron, the walk of the energy in the antenna.

Work is green, a glow is blue, ordinary heat is grey, the valve for heat is a dark grey, and a word stands beside each colour. The streams that
leave add up to the one that enters.
"""

import random

from _p9_jab import FINE, SPIN, bold, dot, ring, rows, state, turn
from _p9_mea import (
    BACK,
    BAD,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    STAR,
    K,
    Plot,
    ball,
    card,
    figure,
    grid,
    hue,
    lines,
    math,
    np,
    page,
    photon,
    sheet,
    star,
    sun,
    tint,
    wavy,
    way,
    words,
)
from _streams import bend, head, split

LEAF, VEIN, PIGMENT, CAROTENE = "#6FAE5B", "#2F6B2A", "#3F8F4A", "#D97706"
VALVE = "#334155"                        # heat by the valve, darker than ordinary heat
STORED = 480.0                           # kJ for one mole of O2
PRICE = 1 / 0.106                        # absorbed photons for one O2 [bjorkman1987]
NAMES = {"work": DONE, "glow": GLOW, "heat": HEAT, "valve": VALVE}

# The way of one electron: potential in volts, place across from 0 to 1, photons so far, energy paid in eV, name (@sec:psn-two-lifts).
WAY = ((0.82, 0.05, 0, "water"), (1.25, 0.20, 0, "hole"), (-0.57, 0.20, 1, "first lift"), (0.37, 0.50, 1, "plastocyanin"), (0.57, 0.62, 1, "second hole"), (-1.20, 0.62, 2, "second lift"), (-0.42, 0.78, 2, "ferredoxin"), (-0.32, 0.93, 2, "NADPH"))


def leaf(c, x, y, a=1.05, b=0.6, turned=0.0, fill=LEAF, edge=VEIN, veins=True, layer=None):
    """A leaf with its middle at (x, y), half its length a, half its width b, turned by an angle in degrees."""
    u, v = math.cos(math.radians(turned)), math.sin(math.radians(turned))

    def at(p, q):
        return (x + p * u - q * v, y + p * v + q * u)

    t = np.linspace(0, 1, 31)
    top = [at(-a + 2 * a * s, b * math.sin(math.pi * s) ** 0.8) for s in t]
    low = [at(a - 2 * a * s, -b * math.sin(math.pi * s) ** 0.8) for s in t]
    more = {} if layer is None else {"layer": layer}
    c.polygon(top + low, fill=fill, color=edge, width=1.1, **more)
    if veins:
        c.segment(at(-1.2 * a, 0), at(0.93 * a, 0), color=edge, width=1.1)
        for p in (-0.5, 0.0, 0.45):
            for s in (1, -1):
                c.segment(at(p * a, 0), at(p * a + 0.28 * a, s * 0.5 * b), color=edge, width=0.8)


def shares(traps, valve=0.0, ordinary=1.0):
    """The shares of a hundred for the traps, the valve and the ordinary losses."""
    whole = traps + valve + ordinary
    return tuple(100 * k / whole for k in (traps, valve, ordinary))


def value(what):
    """One number of the leaf account."""
    return next(float(r["value"]) for r in rows("leaf-account", "extract", "values.csv") if r["what"] == what)


SIDE, TRAP, FIRST = 7, (3, 3), (0, 5)


def walk(seed, steps, stop):
    """A walk between neighbours on a square of 7 by 7 pigments. With stop it ends at the trap."""
    r = random.Random(seed)
    path = [FIRST]
    while len(path) <= steps and not (stop and path[-1] == TRAP):
        x, y = path[-1]
        path.append(r.choice([(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a < SIDE and 0 <= y + b < SIDE]))
    return path


__all__ = [
    "BACK", "BAD", "CAROTENE", "DONE", "FILL", "FINE", "FIRST", "FULL", "GLOW", "GREY", "HEAT", "INK", "LEAF", "NAMES", "PALE", "PIGMENT", "PRICE", "SIDE", "SPIN", "STAR", "STORED", "TRAP", "VALVE", "VEIN", "WAY", "K",
    "Plot", "ball", "bend", "bold", "card", "dot", "figure", "grid", "head", "hue", "leaf", "lines", "math", "np", "page", "photon", "ring", "rows", "shares", "sheet", "split", "star", "state", "sun", "tint",
    "turn", "value", "walk", "wavy", "way", "words",
]
