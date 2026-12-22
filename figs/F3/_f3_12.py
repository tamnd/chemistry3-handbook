"""Shared by the figures of F3, Chapter 12: the colours, the isotopes, the two glasses, and drawing helpers.

The masses and the shares of the isotopes are those of the NIST page "Atomic Weights and Isotopic Compositions with
Relative Atomic Masses" (refs/nistisotopes2015.yaml). The deltas of the juice and of the tap water, the ratio of the
standard water and the two masses of hydrogen are those of NIST TN 1900, example E33 (refs/possolo2015.yaml). The atomic
weights with their intervals are read from elements.yaml. Each number that the text gives is checked here with an `assert`.
"""

import os
import random

import yaml

from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
LIGHT = "#4C7391"        # the light isotope, grey-blue
HEAVY = "#B3471B"        # the heavy isotope, red-brown
MEAN = "#5B3E8C"         # the mean, the atomic weight, violet
OTHER = "#8A5A00"        # a third quantity, brown
JUICE, WATER = "#F2B65A", "#CFE0EC"      # fillings of the two glasses

# (mass in u, share of the atoms, uncertainty of the share)
CHLORINE = ((34.968852682, 0.7576, 0.0010), (36.965902602, 0.2424, 0.0010))
COPPER = ((62.92959772, 0.6915, 0.0015), (64.92778970, 0.3085, 0.0015))
SILVER = ((106.9050916, 0.51839, 0.00008), (108.9047553, 0.48161, 0.00008))
H1, H2 = 1.0078250322, 2.0141017781
R_STANDARD = 155.76e-6                   # heavy atoms for each light one in the standard water VSMOW
DELTA = {"juice": 16.2, "tap": -16.8}    # permil
U_DELTA = 1.7                            # permil, one standard uncertainty

with open(os.path.join(ROOT, "elements.yaml"), encoding="utf-8") as _f:
    _table = yaml.safe_load(_f)
WEIGHT = {e["symbol"]: e["weight"] for e in (_table if isinstance(_table, list) else _table["elements"]) if e.get("weight")}


def mean_mass(isotopes):
    return sum(m * x for m, x, _ in isotopes)


def share(delta):
    """The share of the heavy hydrogen in a water with this delta, in permil."""
    r = R_STANDARD * (1 + delta / 1000)
    return r / (1 + r)


def weight(delta):
    """The atomic weight of hydrogen in a water with this delta, in permil."""
    return H1 + share(delta) * (H2 - H1)


STEP = weight(1) - weight(0)
assert f"{STEP:.2e}" == "1.57e-07"
assert (f"{weight(16.2):.7f}", f"{weight(-16.8):.7f}", f"{weight(0):.7f}") == ("1.0079843", "1.0079791", "1.0079817")
assert (f"{1e6 * share(16.2):.1f}", f"{1e6 * share(-16.8):.1f}", f"{1e6 * share(0):.0f}") == ("158.3", "153.1", "156")
assert f"{1e6 * R_STANDARD * U_DELTA / 1000:.1f}" == "0.3" and f"{U_DELTA * STEP:.1e}" == "2.7e-07"
assert f"{weight(16.2) - weight(-16.8):.1e}" == "5.2e-06" and f"{U_DELTA * STEP * 2 ** 0.5:.1e}" == "3.8e-07"
assert 13.7 < (weight(16.2) - weight(-16.8)) / (U_DELTA * STEP * 2 ** 0.5) < 13.8
assert 6400 < 1 / share(0) < 6430
assert f"{mean_mass(CHLORINE):.2f}" == WEIGHT["Cl"]["abridged"] == "35.45"
assert f"{(CHLORINE[0][0] + CHLORINE[1][0]) / 2:.2f}" == "35.97"
assert abs(mean_mass(COPPER) - 63.546) < 0.001 and WEIGHT["Cu"]["value"] == "63.546"
assert (WEIGHT["Ag"]["value"], WEIGHT["Ag"]["uncertainty"]) == ("107.8682", "0.0002")
assert f"{(107.8682 - SILVER[0][0]) / (SILVER[1][0] - SILVER[0][0]):.5f}" == "0.48164"
assert WEIGHT["H"]["interval"] == ["1.00784", "1.00811"] and WEIGHT["H"]["abridged"] == "1.0080"


def delta_of(a_r):
    """The delta, in permil, of hydrogen with the atomic weight a_r."""
    x = (a_r - H1) / (H2 - H1)
    return 1000 * (x / (1 - x) / R_STANDARD - 1)


INTERVAL = tuple(float(v) for v in WEIGHT["H"]["interval"])
WIDTH = INTERVAL[1] - INTERVAL[0]
assert [round(1e6 * (a - H1) / (H2 - H1)) for a in INTERVAL] == [15, 283]
assert [round(delta_of(a)) for a in INTERVAL] == [-905, 819]
assert abs(weight(-1000) - H1) < 1e-12 and f"{WIDTH:.1e}" == "2.7e-04" and 990 < WIDTH / (U_DELTA * STEP) < 1020
assert f"{WIDTH / 12 ** 0.5:.1e}" == "7.8e-05"

# The lowest and the highest delta of hydrogen in permil, from table 3 of refs/usgsranges2002.yaml, and the rivers of
# data/F3/usgs-rivers-2000.
RANGES = {"sea water": (-2.5, 3.2), "other natural water": (-495, 129), "fruit juice and wine": (-43, 47),
          "crude oil": (-163, -80), "methane": (-531, -71), "hydrogen in the air": (-136, 180),
          "hydrogen from the ground": (-836, -250), "hydrogen from a cylinder": (-813, -56)}
RIVERS = (-198.3, 12.4)
assert (f"{weight(-813):.6f}", f"{weight(-836):.6f}", f"{weight(180):.6f}") == ("1.007854", "1.007851", "1.008010")
assert f"{weight(375):.5f}" == "1.00804" and round(delta_of(1.007845) - delta_of(1.00784)) == 32
assert (f"{weight(RIVERS[0]):.6f}", f"{weight(RIVERS[1]):.6f}") == ("1.007951", "1.007984")


# Lead. Masses in u from refs/nistisotopes2015.yaml. The ratios to lead-204 of two ores: the Bunker Hill mine, Idaho, Emery vein
# (refs/usgsbelt1984.yaml, table 2, number 27) and the Demby-Weist mine, Wisconsin (refs/usgslead1995.yaml, table 1, number 17).
LEAD_MASS = {204: 203.9730440, 206: 205.9744657, 207: 206.9758973, 208: 207.9766525}
LEAD_ORES = {"Bunker Hill": (16.259, 15.387, 35.962), "Demby-Weist": (24.24, 16.22, 43.65)}


def lead_shares(ratios):
    """The shares of the four isotopes of lead from the ratios 206/204, 207/204 and 208/204."""
    counts = dict(zip((204, 206, 207, 208), (1.0, *ratios), strict=True))
    total = sum(counts.values())
    return {a: n / total for a, n in counts.items()}


def lead_weight(shares):
    return sum(LEAD_MASS[a] * x for a, x in shares.items())


assert [f"{lead_weight(lead_shares(r)):.3f}" for r in LEAD_ORES.values()] == ["207.219", "207.169"]
assert [f"{100 * lead_shares(r)[206]:.1f}" for r in LEAD_ORES.values()] == ["23.7", "28.5"]
assert WEIGHT["Pb"]["interval"] == ["206.14", "207.94"] and WEIGHT["Pb"]["abridged"] == "207.2"
# the least share of lead-206 at the lower end (all the rest lead-207), and of lead-208 at the upper end
assert f"{1 - (206.14 - LEAD_MASS[206]) / (LEAD_MASS[207] - LEAD_MASS[206]):.2f}" == "0.83"
assert f"{(207.94 - LEAD_MASS[207]) / (LEAD_MASS[208] - LEAD_MASS[207]):.2f}" == "0.96"


def relative_uncertainty(symbol):
    """The uncertainty of the table divided by the value; for an interval, half its width divided by its middle."""
    w = WEIGHT[symbol]
    if "interval" in w:
        a, b = (float(v) for v in w["interval"])
        return (b - a) / (a + b)
    return float(w["uncertainty"]) / float(w["value"])


def ends(symbol):
    """The two ends of the interval of an element; for one number, the value minus and plus its uncertainty."""
    w = WEIGHT[symbol]
    if "interval" in w:
        return tuple(float(v) for v in w["interval"])
    return float(w["value"]) - float(w["uncertainty"]), float(w["value"]) + float(w["uncertainty"])


def value_and_u(symbol):
    """The middle and the standard uncertainty: the flat shape for an interval, and the uncertainty of the table for one number."""
    a, b = ends(symbol)
    return (a + b) / 2, (b - a) / (12 ** 0.5 if "interval" in WEIGHT[symbol] else 2)


def molar_mass(formula):
    """The molar mass in g/mol and its standard uncertainty for a formula such as {"C": 1, "O": 2}. The atoms of one element share
    their doubt, so it counts as often as the atom, and the elements add as squares."""
    parts = [(n, *value_and_u(s)) for s, n in formula.items()]
    return sum(n * m for n, m, _ in parts), sum((n * u) ** 2 for n, _, u in parts) ** 0.5


CO2 = molar_mass({"C": 1, "O": 2})
assert (f"{CO2[0]:.4f}", f"{CO2[1]:.5f}") == ("44.0094", "0.00072")
assert f"{value_and_u('C')[1]:.5f}" == "0.00058" and f"{value_and_u('O')[1]:.5f}" == "0.00021"
KHP = molar_mass({"C": 8, "H": 5, "K": 1, "O": 4})
assert (f"{KHP[0]:.4f}", f"{KHP[1]:.4f}") == ("204.2206", "0.0047") and f"{KHP[1] / KHP[0]:.1e}" == "2.3e-05"


def tumbler(c, x, y, w, h, colour, full=0.8):
    """A drinking glass with its foot at (x, y), the middle of its lower edge, w wide at the top."""
    foot = 0.36 * w
    def half(z):
        return foot + (w / 2 - foot) * z / h
    top, low = full * h, 0.06 * h
    c.polygon([(x - half(low) + 0.03, y + low), (x + half(low) - 0.03, y + low), (x + half(top) - 0.03, y + top),
               (x - half(top) + 0.03, y + top)], fill=colour, color=colour, width=0.2)
    c.segment((x - half(top), y + top), (x + half(top), y + top), color="muted", width=0.5)
    c.path([(x - w / 2, y + h), (x - foot, y), (x + foot, y), (x + w / 2, y + h)], width=1.1)
    c.segment((x - half(low), y + low), (x + half(low), y + low), width=0.5)


def bottom_axis(c, f, ticks, labels, grid=True):
    """The lower axis of a frame f, with no axis on the left: for rows of bars that have their names beside them."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    for t, words in zip(ticks, labels, strict=True):
        if grid:
            c.path([f(t, y0), f(t, y1)], color="light", width=0.4)
        c.tick(f(t, y0), (0, 1))
        c.label(f(t, y0), words, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([f(x0, y0), f(x1, y0)], width=0.8)


def scatter_dots(n, seed, gap):
    """n places in the unit square, no two of them closer than gap; the same places on each run."""
    rng, out = random.Random(seed), []
    while len(out) < n:
        p = (rng.uniform(0.02, 0.98), rng.uniform(0.02, 0.98))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in out):
            out.append(p)
    return out


__all__ = ["CHLORINE", "CO2", "COPPER", "DELTA", "H1", "H2", "HEAVY", "INTERVAL", "JUICE", "KHP", "LEAD_MASS", "LEAD_ORES", "LIGHT", "MEAN", "OTHER", "RANGES", "RIVERS",
           "R_STANDARD", "SILVER", "STEP", "U_DELTA", "WATER", "WEIGHT", "WIDTH", "bottom_axis", "delta_of", "ends", "lead_shares", "lead_weight", "mean_mass",
           "molar_mass", "relative_uncertainty", "scatter_dots", "share", "tint", "tumbler",
           "value_and_u", "weight"]
