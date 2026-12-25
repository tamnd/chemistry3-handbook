"""Shared by the figures of P6, Chapter 7: the sums over the levels of the hydrogens, of hydrogen iodide and of iodine, the constants
that follow from them, the measured points, and the things that come back on the pages: a card with two halves, a ladder with
bars, a line on which equal steps are equal factors.

All numbers are computed here from the masses and spectra of `_p6_numbers.py`, and an `assert` compares them with the text.
H is blue and nearly white, D is brown and filled. X is blue, Y is brown.
"""

import csv
from math import comb, log10
from pathlib import Path

from _p6_05 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, R, SMALL, STORE, TEX, THETA_R, THETA_V, WAY, WEIGHT, arrow,
                    card, cos, elements, equal_steps, exp, graph, hatch, log, many_bar, measured, named, page, pi, places, power, radians,
                    random, rect, sin, spin_arrow, spring, sqrt, tint, two_atoms, words)
from _p6_numbers import CONSTANTS, K_B, KELVIN_CM, MASS, thermal_wavelength

DATA = Path(__file__).parents[2] / "data"
ROOM = 298.15
SPINS = {"H2": (1 / 4, 3 / 4), "D2": (6 / 9, 3 / 9), "HD": (1, 1), "HI": (1, 1)}         # for even and odd J, divided by all spin states


# ---------------------------------------------------------------------------------------------- the sums
def term(f, j, t):
    """The term of the level J, with the weight of the spins."""
    return SPINS.get(f, (0.5, 0.5))[j % 2] * (2 * j + 1) * exp(-j * (j + 1) * THETA_R[f] / t)


def rot(f, t):
    """The sum of the turning."""
    top = int(8 * sqrt(t / THETA_R[f])) + 12
    return sum(term(f, j, t) for j in range(top))


def vib(f, t):
    """The sum of the shaking, with equal steps."""
    return equal_steps(THETA_V[f] / t)[0]


def zero_point(f):
    """The lowest level above the bottom of the well, in 1/cm."""
    return CONSTANTS[f][0] / 2 - CONSTANTS[f][1] / 4


def both(f, t):
    """Shaking and turning together, with a bond that is no spring and that grows when it shakes."""
    we, wexe, be, alphae = CONSTANTS[f]
    total, last = 0.0, -1.0
    for v in range(60):
        g = we * (v + 0.5) - wexe * (v + 0.5) ** 2 - zero_point(f)
        b = be - alphae * (v + 0.5)
        if g <= last or b <= 0 or g * KELVIN_CM / t > 60:
            break
        last = g
        for j in range(500):
            x = (g + b * j * (j + 1)) * KELVIN_CM / t
            if x > 60:
                break
            total += SPINS.get(f, (0.5, 0.5))[j % 2] * (2 * j + 1) * exp(-x)
    return total


def flying(mass, t, p=1e5):
    """The room of one molecule, in cubes of its wavelength."""
    return K_B * t / p / thermal_wavelength(mass, t) ** 3


# ---------------------------------------------------------------------------------------------- hydrogen
WAVE = R * KELVIN_CM                                                                       # J/mol for one 1/cm
FLOORS = {f: zero_point(f) for f in ("H2", "HD", "D2")}
STEP = 2 * FLOORS["HD"] - FLOORS["H2"] - FLOORS["D2"]                                      # 1/cm
D_E0 = STEP * WAVE                                                                         # J/mol
MASSES = (WEIGHT["HD"] ** 2 / (WEIGHT["H2"] * WEIGHT["D2"])) ** 1.5


def ratio(f, t):
    """The square of the sum of HD, divided by the sums of the two others."""
    return f("HD", t) ** 2 / (f("H2", t) * f("D2", t))


def floor(t, e=None):
    return exp(-(D_E0 if e is None else e) / (R * t))


def k_hd(t):
    return MASSES * ratio(rot, t) * ratio(vib, t) * floor(t)


def share_hd(k):
    return sqrt(k) / (2 + sqrt(k))


assert [f"{v:.2f}" for v in FLOORS.values()] == ["2170.27", "1883.66", "1542.30"] and f"{STEP:.2f} {D_E0:.1f} {MASSES:.4f}" == "54.76 655.0 1.1928"
assert [f"{k_hd(t):.2f}" for t in (50, 83, 100, 195, ROOM, 1000, 2000)] == ["1.34", "2.07", "2.26", "2.87", "3.26", "3.90", "3.99"]
assert [f"{rot(f, ROOM):.3f}" for f in ("HD", "H2", "D2")] == ["4.988", "1.922", "3.636"] and abs(ratio(rot, ROOM) - 3.5604) < 6e-4


def rows(path):
    with open(DATA / path, encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(line for line in f if not line.startswith("#"))]


POINTS = [(r["T_K"], r["K"]) for r in rows("P6/hydrogen-1948/extract/figure-5-points.csv")]
assert len(POINTS) == 17

# ---------------------------------------------------------------------------------------------- hydrogen iodide
HI_FLOOR = -8150.0                                                                         # J/mol, cox1989
HI_MASSES = (WEIGHT["HI"] ** 2 / (WEIGHT["H2"] * WEIGHT["I2"])) ** 1.5


def turns(f, t):
    """The short formula, with the symmetry number."""
    return t / THETA_R[f] / (1 if f in ("HD", "HI") else 2)


def k_hi(t, care=2):
    """care 0: short formulas; 1: the full sum for the turning of H2; 2: the full sums for all three."""
    if care == 2:
        q = both("HI", t) ** 2 / (both("H2", t) * both("I2", t))
    else:
        h2 = rot("H2", t) if care else turns("H2", t)
        q = (turns("HI", t) * vib("HI", t)) ** 2 / (h2 * vib("H2", t) * turns("I2", t) * vib("I2", t))
    return HI_MASSES * q * exp(-HI_FLOOR / (R * t))


BULBS = sorted((r["t_C"], 4 * (1 - r["xi_found"]) ** 2 / r["xi_found"] ** 2) for r in rows("P4/hydrogen-iodide-1899/extract/table-10.csv"))
assert [f"{k_hi(700.15, i):.1f}" for i in range(3)] == ["56.9", "54.7", "54.4"] and f"{dict(BULBS)[427]:.1f}" == "52.9" and len(BULBS) == 11

# ---------------------------------------------------------------------------------------------- iodine
I_BOND = 148822.0                                                                          # J/mol


def i_states(t):
    """The states of two atoms, divided by those of the molecule."""
    return (4 * flying(MASS["I"], t)) ** 2 / (flying(WEIGHT["I2"], t) * both("I2", t))


def k_i(t):
    return i_states(t) * exp(-I_BOND / (R * t))


def split(t, p):
    """The share of split molecules at the pressure p in bar."""
    return sqrt(k_i(t) / (k_i(t) + 4 * p))


assert [f"{split(1600, p):.3f}" for p in (0.01, 0.1, 1)] == ["0.994", "0.945", "0.675"]
assert f"{i_states(1000):.1e} {k_i(1000):.1e}" == "1.8e+05 3.1e-03"


# ---------------------------------------------------------------------------------------------- shuffled cards
def shuffle(steps, seed=1, n=100):
    """n cards HH and n cards DD after some steps. In a step two cards are drawn and swap one half. The numbers at random
    are x -> 48271 x mod (2^31 - 1), as in interactive/shuffle-in-frames, so that paper and screen show the same heap."""
    cards = [["H", "H"] for _ in range(n)] + [["D", "D"] for _ in range(n)]
    x = 7919 * seed

    def draw(m):
        nonlocal x
        x = x * 48271 % 2147483647
        return int(m * x / 2147483647)
    for _ in range(10):
        draw(2)
    for _ in range(steps):
        i = draw(2 * n)
        j = (i + 1 + draw(2 * n - 1)) % (2 * n)
        a, b = draw(2), draw(2)
        cards[i][a], cards[j][b] = cards[j][b], cards[i][a]
    return cards


def count_hd(cards):
    return sum(a != b for a, b in cards)


# ---------------------------------------------------------------------------------------------- drawing
KIND = {"H": WAY, "D": MANY, "A": WAY, "B": MANY, "C": FACTOR}


def half(c, x, y, s, a=0.5, turn=0.0, blank=False):
    """Half a card: a square with its letter and its middle at (x, y). blank leaves the letter out, for a card under others."""
    color, t = KIND[s], radians(turn)
    pts = [(x + a / 2 * (u * cos(t) - v * sin(t)), y + a / 2 * (u * sin(t) + v * cos(t))) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.path(pts, closed=True, color=color, width=0.9, fill=tint(color, 0.93 if s in "HA" else 0.62))
    if not blank:
        words(c, x, y, s, color=color)


def pair(c, x, y, two, a=0.5, blank=False):
    """A card with its middle at (x, y). two has its two letters."""
    half(c, x - a / 2, y, two[0], a, blank=blank)
    half(c, x + a / 2, y, two[1], a, blank=blank)


def gas(c, x, y, two, turn=0.0, r=0.27, light=False):
    """A molecule of two hydrogens with its middle at (x, y). H is nearly white, D is filled, and both are of one size, because
    the cloud of the electrons is the same. light leaves the letters out."""
    dx, dy = 0.82 * r * cos(radians(turn)), 0.82 * r * sin(radians(turn))
    for s, k in zip(two, (-1, 1)):
        p = (x + k * dx, y + k * dy)
        c.circle(p, r, color=KIND[s], width=0.9, fill=tint(KIND[s], 0.93 if s == "H" else 0.62), layer=MARK)
        if not light:
            c.text(p, s, pos="center", color=KIND[s], **({"size": SMALL} if r < 0.25 else {}))


def rungs(c, x0, x1, y0, k, energies, color="ink", width=1.4):
    """The levels of a ladder as lines. k is the height of one unit of energy."""
    for e in energies:
        c.segment((x0, y0 + k * e), (x1, y0 + k * e), color=color, width=width)


def scale(c, x0, x1, y, low, high, ticks, names=None):
    """A line from the power low to the power high of ten, on which equal steps are equal factors. Gives back the place of a number."""
    def at(v):
        return x0 + (x1 - x0) * (log10(v) - low) / (high - low)
    c.segment((x0, y), (x1, y), width=0.9)
    for i, v in enumerate(ticks):
        c.segment((at(v), y - 0.09), (at(v), y + 0.09), width=0.9)
        words(c, at(v), y - 0.36, names[i] if names else f"{v:g}", size=SMALL)
    return at


def curve(c, g, f, a, b, color, name=None, at=None, dash=None, width=1.6, pos="right", size=None):
    """A computed line with its name at a point of the graph."""
    g.curve(f, a, b, color=color, width=width, **({"dash": dash} if dash else {}))
    if name:
        words(c, *g(*at), name, pos=pos, color=color, **({"size": size} if size else {}))


def dots(c, g, points, r=0.075, color=MEASURED):
    measured(c, [g(*p) for p in points], r=r, **({} if color == MEASURED else {"colour": color}))


def big(x, digits=2):
    """A number for the page: with a comma from 10,000 on, else as it is."""
    return f"{x:,.0f}".replace(",", "{,}") if x >= 1e4 else f"{x:.{digits}f}"


__all__ = ["BACK", "BULBS", "CONSTANTS", "D_E0", "ENERGY", "FACTOR", "FILL", "FLOORS", "FULL", "GREY", "HI_FLOOR", "HI_MASSES", "I_BOND",
           "KELVIN_CM", "KIND", "MANY", "MARK", "MASS", "MASSES", "MEASURED", "POINTS", "R", "ROOM", "SMALL", "SPINS", "STEP", "STORE", "TEX",
           "THETA_R", "THETA_V", "WAVE", "WAY", "WEIGHT", "arrow", "big", "both", "card", "comb", "cos", "count_hd", "curve", "dots", "elements",
           "equal_steps", "exp", "floor", "flying", "gas", "graph", "half", "hatch", "i_states", "k_hd", "k_hi", "k_i", "log", "log10", "many_bar",
           "measured", "named", "page", "pair", "pi", "places", "power", "radians", "random", "ratio", "rect", "rot", "rungs", "scale",
           "share_hd", "shuffle", "sin", "spin_arrow", "split", "spring", "sqrt", "term", "tint", "turns", "two_atoms", "vib", "words"]
