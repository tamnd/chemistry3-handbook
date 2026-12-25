"""P6, How to use this book, fig:p6-kt-ruler. The steps of flying, turning, shaking and light, divided by kT at 25 degrees."""

import csv
import math

from _p6 import ENERGY, FACTOR, GREY, MANY, STRUT, WAY, page, tint
from _p6_00 import W
from _p6_numbers import C_CM, DALTON, K_B, KELVIN_CM, ROOT, H

from chb.figlib import FULL, figure

T = 298.15
DATA = {r["formula"]: r for r in csv.DictReader((ROOT / "data/Q1/diatomic-constants/extract/constants.csv").open(encoding="utf-8"))}


def turn(name):
    """The first step of the turning, 2B, in kT."""
    return 2 * (float(DATA[name]["be"]) - float(DATA[name]["alphae"]) / 2) * KELVIN_CM / T


def shake(name):
    """The first step of the shaking, in kT."""
    return (float(DATA[name]["we"]) - 2 * float(DATA[name]["wexe"])) * KELVIN_CM / T


FLY = 3 * H**2 / (8 * 39.95 * DALTON * 0.1**2) / (K_B * T)           # argon in a box with an edge of 10 cm, from 1 to 2 in one direction
LIGHT = H * C_CM / 500e-7 / (K_B * T)                                # 500 nm
MARKS = [(FLY, "an argon atom", "that flies in a litre", WAY, 0), (turn("N2"), "$\\mathrm{N_2}$", "turns", FACTOR, 0), (shake("I2"), "$\\mathrm{I_2}$", "shakes", MANY, 1),
         (shake("N2"), "$\\mathrm{N_2}$", "shakes", MANY, 0), (LIGHT, "green", "light", ENERGY, 1)]
assert [f"{v:.1g}" for v, *_ in MARKS] == ["6e-20", "0.02", "1", "1e+01", "1e+02"], [v for v, *_ in MARKS]
LO, HI = -20, 3
X0, X1 = 0.6, W - 0.6


def at(v):
    return X0 + (X1 - X0) * (math.log10(v) - LO) / (HI - LO)


@figure("p6-00-kt-ruler", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="A long ruler with powers of ten from ten to the minus 20 to 1000. A red line stands at 1, where a step is as large as kT. A flying argon atom has a step near ten to the minus 19, far on the left. The turning of nitrogen is at 0.02, "
            "the shaking of iodine at 1, the shaking of nitrogen at 11 and green light at 97.")
def ruler(c):
    page(c, FULL, 1.9)
    y = 1.55
    c.polygon([(X0, y - 0.2), (at(1), y - 0.2), (at(1), y + 0.2), (X0, y + 0.2)], fill=tint(WAY, 0.85), color=None)
    c.polygon([(at(1), y - 0.2), (X1, y - 0.2), (X1, y + 0.2), (at(1), y + 0.2)], fill=tint(ENERGY, 0.85), color=None)
    for k in range(LO, HI + 1):
        c.segment((at(10.0**k), y - 0.2), (at(10.0**k), y + (0.2 if k % 5 == 0 else 0.0)), width=0.8)
        if k % 5 == 0 and k:
            c.text((at(10.0**k), y - 0.55), f"$10^{{{k}}}$", size="small", gap=0)
    c.segment((at(1), y - 0.35), (at(1), y + 0.35), color=ENERGY, width=2.2)
    c.text((at(1), y - 0.62), "1", size="small", color=ENERGY, gap=0)
    c.text((at(1) - 0.2, 0.3), STRUT + "small steps: many levels in use", pos="left", size="small", color=WAY, gap=0)
    c.text((X1 + 0.5, 0.3), STRUT + "large steps", pos="left", size="small", color=ENERGY, gap=0)
    for v, one, two, ink, up in MARKS:
        x, top = at(v), 2.35 + 1.15 * up
        c.arrow((x, top), (x, y + 0.24), color=ink, width=1.2)
        side = {"an argon atom": 0.0}.get(one, 0.0)
        shift = 0.75 if one == "an argon atom" else side
        c.text((x + shift, top + 0.62), STRUT + one, size="small", color=ink, gap=0)
        c.text((x + shift, top + 0.24), STRUT + two, size="small", color=ink, gap=0)
    c.text((X0, 4.45), "first step divided by $kT$, at 25 °C", pos="right", size="small", color=GREY, gap=0)
