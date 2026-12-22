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


def scatter_dots(n, seed, gap):
    """n places in the unit square, no two of them closer than gap; the same places on each run."""
    rng, out = random.Random(seed), []
    while len(out) < n:
        p = (rng.uniform(0.02, 0.98), rng.uniform(0.02, 0.98))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in out):
            out.append(p)
    return out


__all__ = ["CHLORINE", "COPPER", "DELTA", "H1", "H2", "HEAVY", "JUICE", "LIGHT", "MEAN", "OTHER", "SILVER", "STEP", "WATER",
           "WEIGHT", "mean_mass", "scatter_dots", "share", "tint", "tumbler", "weight"]
