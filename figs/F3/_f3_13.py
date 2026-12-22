"""Shared by the figures of F3, Chapter 13: the colours, the two balls, the fifteen distances to the Sun, and helpers.

The values of the balls and of the Avogadro constant are read from data/F3/bartl-2017, and the distances to the Sun from
data/F3/youden-sp672 (Youden 1984, Table 16). The constants are read from constants/*.yaml. The length of the astronomical
unit is the one of the SI Brochure, Table 8. Each number that the text gives is checked here with an `assert`.
"""

import csv
import math
from pathlib import Path

import yaml

from chb.figlib import tint

ROOT = Path(__file__).resolve().parents[2]

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a measured value, and the ball, grey-blue
FIXED = "#B3471B"        # the value that is fixed, red-brown
DOUBT = "#5B3E8C"        # an uncertainty, violet
OTHER = "#8A5A00"        # a second kind of value, brown


def rows(path):
    with (ROOT / path).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


CONST = {}
for _name in ("si", "exact", "measured", "adopted"):
    CONST |= yaml.safe_load((ROOT / f"constants/{_name}.yaml").read_text(encoding="utf-8"))
NA = float(CONST["N_A"]["value"])
assert NA == 6.02214076e23

# The distance to the Sun: (name, year, value, low, high) in millions of miles, and the length that is fixed since 2012.
AU = 149597870700 / 1609.344 / 1e6
SUN = [(r["source"], int(r["year"]), float(r["value_million_miles"]), float(r["low_million_miles"]), float(r["high_million_miles"]))
       for r in rows("data/F3/youden-sp672/extract/sun.csv")]
assert f"{AU:.4f}" == "92.9558" and len(SUN) == 15
HOLDS = [low <= AU <= high for _, _, _, low, high in SUN]
OFF = [(v - AU) / ((high - low) / 2) for _, _, v, low, high in SUN]        # distance from the fixed length in half widths
IN_OLD = [a[3] <= b[2] <= a[4] for a, b in zip(SUN, SUN[1:], strict=False)]
assert [i + 1 for i, h in enumerate(HOLDS) if h] == [8, 14] and sum(IN_OLD) == 0 and len(IN_OLD) == 14
assert (SUN[9][:2], round(abs(OFF[9])), SUN[14][:2], round(abs(OFF[14]))) == (("Millstone Hill", 1958), 82, ("Soviets", 1961), 48)

# The balls of 2017: {(sphere, laboratory): {quantity: (value, standard uncertainty)}}
BALL = {}
for _r in rows("data/F3/bartl-2017/extract/spheres.csv"):
    BALL.setdefault((_r["sphere"], _r["laboratory"]), {})[_r["quantity"]] = (float(_r["value"]), float(_r["standard_uncertainty"]))
FIRST, SECOND = BALL["Si28kg01a", "PTB"], BALL["Si28kg01b", "PTB"]


def count(ball):
    """(number of atoms, amount in mol, Avogadro constant, diameter in mm) of a ball, from its volume, cell, mass and molar mass."""
    v, a, m, molar = (ball[k][0] for k in ("volume", "cell_edge", "mass", "molar_mass"))
    atoms = 8 * v / (a * 1e-10) ** 3
    return atoms, m / molar, atoms * molar / m, 10 * (6 * v / math.pi) ** (1 / 3)


ATOMS, AMOUNT, NA_BALL, WIDE = count(FIRST)
EDGE = FIRST["cell_edge"][0]                                               # pm
U_WIDE = WIDE * 1e6 * FIRST["volume"][1] / FIRST["volume"][0] / 3          # nm
assert (f"{WIDE:.5f}", f"{ATOMS:.5e}", f"{AMOUNT:.6f}", f"{NA_BALL:.7e}") == ("93.72372", "2.15278e+25", "35.747677", "6.0221405e+23")
assert f"{U_WIDE:.1f}" == "0.2" and f"{(EDGE * 1e-10) ** 3:.6e}" == "1.601911e-22" and f"{FIRST['volume'][0] / (EDGE * 1e-10) ** 3:.6e}" == "2.690969e+24"
assert f"{(NA_BALL / NA - 1) * 1e9:.0f}" == "-40" and f"{(count(SECOND)[2] / NA - 1) * 1e9:.0f}" == "-36"
assert abs(NA_BALL / 1e23 - 6.022140516) < 2e-9 and abs(count(SECOND)[2] / 1e23 - 6.022140539) < 2e-9
ACROSS = WIDE * 1e9 / EDGE                                                 # cells side by side across the ball
assert f"{ACROSS / 1e6:.1f}" == "172.6"
LAYER = EDGE / math.sqrt(8)                                                # pm, the distance of the {220} layers
assert f"{LAYER:.3f}" == "192.015"


def join(values):
    """Weighted mean of [(value, u)]: (mean, u of the mean, chi squared, Birge ratio, [distance of each in its own u])."""
    w = [1 / u ** 2 for _, u in values]
    mean = sum(a * v for a, (v, _) in zip(w, values, strict=True)) / sum(w)
    z = [(v - mean) / u for v, u in values]
    chi = sum(k * k for k in z)
    return mean, 1 / math.sqrt(sum(w)), chi, math.sqrt(chi / (len(values) - 1)), z


# The seven values of the Avogadro constant, as the digits after 6.02214, so 0.76 is 6.02214076: (laboratory, road, value, u)
SEVEN = [(n, "ball" if "spheres" in r["way"] else "balance", (float(r["value_1e23_per_mol"]) - 6.02214) * 1e6, float(r["standard_uncertainty_1e23_per_mol"]) * 1e6)
         for r, n in zip(rows("data/F3/bartl-2017/extract/avogadro.csv")[1:8],
                         ("balls of 2015", "ball in Japan 2017", "balls of 2017", "USA, older balance", "USA, newer balance", "Canada", "France"), strict=True)]
SEVEN_MEAN, SEVEN_U, SEVEN_CHI, SEVEN_RB, SEVEN_Z = join([r[2:] for r in SEVEN])
assert (f"{SEVEN_MEAN:.3f}", f"{SEVEN_U:.3f}", round(SEVEN_CHI), f"{SEVEN_RB:.1f}") == ("0.752", "0.035", 22, "1.9")

# The sixteen values of the constant of gravitation, in 1e-11 m3/(kg s2): CODATA 2022 (Mohr and others 2025), Table XXX
GRAVITY = [("NIST 1982", 6.67248, 0.00043), ("Moscow 1996", 6.6729, 0.0005), ("Los Alamos 1997", 6.67398, 0.00070), ("Washington 2000", 6.674255, 0.000092),
           ("BIPM 2001", 6.67559, 0.00027), ("Wuppertal 2002", 6.67422, 0.00098), ("New Zealand 2003", 6.67387, 0.00027), ("Wuhan 2005", 6.67222, 0.00087),
           ("Zurich 2006", 6.67425, 0.00012), ("Wuhan 2009", 6.67349, 0.00018), ("BIPM 2014", 6.67554, 0.00016), ("Florence 2014", 6.67191, 0.00099),
           ("Irvine 2014", 6.67435, 0.00013), ("Wuhan 2018, T", 6.674184, 0.000078), ("Wuhan 2018, A", 6.674484, 0.000077), ("JILA 2018", 6.67260, 0.00025)]
G_MEAN, G_U, G_CHI, G_RB, G_Z = join([r[1:] for r in GRAVITY])


def shiny(c, x, y, r, dark=0.25, light=0.95, n=9):
    """A ball of silicon with light from the upper left."""
    for k in range(n):
        t = k / (n - 1)
        c.circle((x - 0.32 * r * t, y + 0.35 * r * t), r * (1 - 0.8 * t), fill=tint("#475569", dark + (light - dark) * t), color="none", width=0)


__all__ = ["ACROSS", "AMOUNT", "ATOMS", "AU", "BALL", "CONST", "DOUBT", "EDGE", "FIRST", "FIXED", "GRAVITY", "G_MEAN", "G_RB", "G_U", "G_Z", "HOLDS", "IN_OLD", "LAYER", "NA", "NA_BALL",
           "OFF", "OTHER", "READ", "SECOND", "SEVEN", "SEVEN_MEAN", "SEVEN_RB", "SEVEN_U", "SEVEN_Z", "SUN", "U_WIDE", "WIDE", "count", "join", "rows", "shiny", "tint"]
