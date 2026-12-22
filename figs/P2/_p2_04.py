"""Shared by the figures of P2, Chapter 4: the colours of the chapter and the numbers of the text.

The system is always teal (the accent), its surroundings are always orange, and water is always the same light blue.
Each number that the text of the chapter gives is checked here with an `assert`.
"""

import math
from pathlib import Path

import yaml

from chb.figlib import BACK, tint

SURR = "#B45309"         # the surroundings, and the heat that goes to them
WATER = "#2B6CB0"        # ice and water
DYE = "#86198F"          # a dye
ZERO_C = 273.15          # K

# ---------------------------------------------------------------------------------------- energies of Section 4.1, kJ/mol
M_WATER = 18.015                                       # g/mol
DH_FUS = 333.427 * M_WATER                             # J/mol, ice to water at 0 °C (feistel2006, table 19)
assert round(DH_FUS) == 6007
T0 = 298.15                                            # K, the temperature of the table
TABLE = yaml.safe_load((Path(__file__).resolve().parents[2] / "thermo" / "nbs270.yaml").read_text())["species"]    # wagman1968


def of(key, *terms):
    """The sum of a value of the table over (coefficient, species); the products count plus and the reactants minus."""
    return sum(n * TABLE[name][key] for n, name in terms)


VAPORIZE = ((1, "H2O(g)"), (-1, "H2O(l)"))
PACK = ((1, "NH4+(aq)"), (1, "NO3-(aq)"), (-1, "NH4NO3(cr)"))
DH_VAP, DH_PACK = of("dfH", *VAPORIZE), of("dfH", *PACK)                                  # kJ/mol
assert round(DH_VAP) == 44 and round(DH_PACK, 2) == 25.69
assert round(TABLE["H2O(l)"]["Cp"] / M_WATER, 2) == 4.18                               # J/(g K), the coffee


# ------------------------------------------------------------------------------------------------- things that you can see
def cube(c, x, y, a=1.0, melt=0.0, **kw):
    """An ice cube with the lower left corner of its front at (x, y). melt > 0 makes it lower and rounder, and gives it
    a puddle of the volume that it has lost."""
    if melt:
        puddle(c, x + 0.62 * a, y + 0.02 * a, a * (0.75 + 0.4 * melt))
    k = 1 - melt
    if k <= 0.02:
        return
    s = a * k ** (1 / 3)
    x += (a - s) / 2
    d = 0.36 * s
    faces = (([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 0.80),
             ([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], 0.92),
             ([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], 0.66))
    for pts, t in faces:
        c.path(pts, closed=True, color=WATER, width=0.8, fill=tint(WATER, t))
    c.segment((x + 0.2 * s, y + 0.55 * s), (x + 0.2 * s, y + 0.8 * s), color="white", width=1.4)


def puddle(c, x, y, r):
    """Water on a table, seen a little from above."""
    pts = [(x + r * (1 + 0.06 * math.sin(3 * t)) * math.cos(t), y + 0.24 * r * math.sin(t))
           for t in (2 * math.pi * i / 60 for i in range(60))]
    c.path(pts, closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.8), layer=BACK)

# ------------------------------------------------------------------------------------------ counting, Section 4.2
W_100 = math.comb(100, 50)
assert f"{W_100:.3e}" == "1.009e+29" and f"{2 ** 100:.3e}" == "1.268e+30"
assert round(100 * W_100 / 2 ** 100) == 8
assert round(100 * sum(math.comb(100, k) for k in range(40, 61)) / 2 ** 100) == 96
assert f"{2 ** 100 * 10 / 3.156e7:.0e}" == "4e+23" and f"{2 ** 100 / 1e9 / 3.156e7:.0e}" == "4e+13"
assert math.comb(20, 10) == 184756 and math.comb(10, 5) == 252
assert f"{math.comb(200, 10):.1e}" == "2.2e+16" and f"{2 ** 40:.1e}" == "1.1e+12"


def ways(places, packets):
    """The number of ways to share the packets among the places."""
    return math.comb(places + packets - 1, packets)


assert [ways(3, k) * ways(3, 4 - k) for k in range(5)] == [15, 30, 36, 30, 15] and ways(6, 4) == 126
_far = sum(ways(25, k) * ways(25, 50 - k) for k in range(40, 51))
assert round(ways(50, 50) / _far) == 861


def blocks(c, x, y, places, colour, cols=5, a=1.0):
    """A solid as a square grid of places; each place shows its packets as dots. (x, y) is the upper left corner."""
    spots = {1: ((0, 0),), 2: ((-1, 0), (1, 0)), 3: ((-1, -1), (1, -1), (0, 1)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1)),
             5: ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0)), 6: ((-1, -1), (1, -1), (-1, 1), (1, 1), (-1, 0), (1, 0))}
    for i, n in enumerate(places):
        px, py = x + a * (i % cols), y - a * (i // cols)
        c.path([(px, py), (px + a, py), (px + a, py - a), (px, py - a)], closed=True, color="muted", width=0.5,
               fill=tint(colour, 0.93))
        for dx, dy in spots.get(n, ()):
            c.circle((px + a / 2 + 0.26 * a * dx, py - a / 2 + 0.26 * a * dy), 0.11 * a, color=colour, fill=colour)


# ----------------------------------------------------------------------------------------- entropy and heat, Section 4.3
K_B, N_A = 1.380649e-23, 6.02214076e23                # exact, J/K and 1/mol
assert f"{TABLE['H2O(l)']['S'] / K_B / math.log(10):.1e}" == "2.2e+24"                    # the digits of W for a mole of water
assert f"{N_A * K_B * math.log(2):.2f}" == "5.76" and f"{N_A * math.log10(2):.1e}" == "1.8e+23"
_gain, _loss = 836 / 293.15, 836 / 332.65                                                 # the coffee and the room, J/K
assert (f"{_gain:.3f}", f"{_loss:.3f}", f"{_gain - _loss:.3f}") == ("2.852", "2.513", "0.339")
assert f"{(_gain - _loss) / K_B:.1e}" == "2.5e+22" and round((_gain - _loss) / K_B / math.log(10) / 1e22, 1) == 1.1


def melt(t, steps=1000):
    """The enthalpy and the entropy of melting at t, with the heat capacities of ice (feistel2006, table 13) and water."""
    h, s, d = DH_FUS, DH_FUS / ZERO_C, (t - ZERO_C) / steps
    for i in range(steps):
        x = ZERO_C + (i + 0.5) * d
        ice = (1999.98 + (2073.48 - 1999.98) * (x - 260) / 10) * M_WATER / 1000
        c = TABLE["H2O(l)"]["Cp"] - ice
        h, s = h + c * d, s + c * d / x
    return h, s


_h, _s = melt(ZERO_C - 10)
assert f"{_s - _h / (ZERO_C - 10):.2f}" == "-0.81"
