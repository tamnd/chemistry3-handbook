"""Shared by the figures of P2, Chapter 3: the colours of the chapter, the table of energies and the numbers of the text.

The system is always teal, heat that enters it is blue and heat that leaves it is orange. The energies come from
thermo/nbs270.yaml, and each number that the text of the chapter gives is checked here with an `assert`.
"""

import os

import yaml

from chb.figlib import BACK, tint
from chb.figlib import elements as el

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SYSTEM = "#0F6868"       # the system, its border and its energy
HEAT_IN = el.role("heat in")
HEAT_OUT = el.role("heat out")
WATER = "#2B6CB0"        # water in a vessel
RED = el.role("negative")          # the thread of a thermometer

with open(os.path.join(ROOT, "thermo", "nbs270.yaml"), encoding="utf-8") as file:
    TABLE = yaml.safe_load(file)["species"]


def hf(species):
    """The enthalpy of formation from the table (kJ/mol)."""
    return TABLE[species]["dfH"]


def cp(species):
    """The molar heat capacity at constant pressure from the table (J/(mol K))."""
    return TABLE[species]["Cp"]


def dh(left, right):
    """The enthalpy of a reaction from two maps {species: coefficient} (kJ/mol)."""
    return sum(n * hf(s) for s, n in right.items()) - sum(n * hf(s) for s, n in left.items())


# ------------------------------------------------------------------------------------------ molar masses, g/mol
MASS = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Cl": 35.45, "Ca": 40.078, "Fe": 55.845}


def molar(**atoms):
    return sum(MASS[s] * n for s, n in atoms.items())


M_WATER = molar(H=2, O=1)
C_WATER = cp("H2O(l)") / M_WATER                       # J/(g K)
assert round(C_WATER, 2) == 4.18

# ------------------------------------------------------------------------------------------ the two packs of the opening
# 10.0 g of salt in water, 100 g together, that starts at 20.0 °C and loses no heat. The mixture warms as water does.
ROOM = 20.0
DH_COLD = dh({"NH4NO3(cr)": 1}, {"NH4+(aq)": 1, "NO3-(aq)": 1})
DH_HOT = dh({"CaCl2(cr)": 1}, {"Ca^2+(aq)": 1, "Cl-(aq)": 2})
N_COLD = 10.0 / molar(N=2, H=4, O=3)                   # mol
N_HOT = 10.0 / molar(Ca=1, Cl=2)
Q_COLD, Q_HOT = N_COLD * DH_COLD, N_HOT * DH_HOT       # kJ, the heat that brings the pack back to 20.0 °C
T_COLD, T_HOT = (ROOM - 1000 * q / (100 * C_WATER) for q in (Q_COLD, Q_HOT))
assert (round(DH_COLD, 2), round(DH_HOT, 2)) == (25.69, -81.35)
assert (round(Q_COLD, 1), round(Q_HOT, 1)) == (3.2, -7.3)
assert (round(T_COLD, 1), round(T_HOT, 1)) == (12.3, 37.5)


# ------------------------------------------------------------------------------------------ things that you can see
# The places of the crystals at the bottom of a bag, as parts of its width and height.
GRAINS = [(0.16, 0.14), (0.27, 0.12), (0.22, 0.3), (0.4, 0.15), (0.35, 0.33), (0.52, 0.12), (0.47, 0.3), (0.64, 0.15),
          (0.6, 0.34), (0.76, 0.13), (0.71, 0.29), (0.84, 0.18)]


def bag(c, x, y, w, h, fill=None, grains=0, edge="ink"):
    """A flat plastic bag with its seams, the lower left corner at (x, y). grains draws the crystals at its bottom."""
    c.rounded_rect(x, y, x + w, y + h, 0.12 * h, color=edge, width=1.0, fill=fill or tint(WATER, 0.86), layer=BACK)
    for s in (0.05 * w, 0.95 * w):
        c.segment((x + s, y + 0.12 * h), (x + s, y + 0.88 * h), color="muted", width=0.5)
    s = 0.035 * w
    for a, b in GRAINS[:grains]:
        p = (x + a * w, y + b * h)
        c.path([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)], closed=True,
               color="ink", width=0.4, fill="white")


def thermometer(c, x, y, h, low, high, value, w=0.28, ticks=(), side=-1, words=True):
    """A thermometer that stands at (x, y), with a scale from low to high over the height h, and its thread at value.
    Gives the height of a temperature on the page."""
    def at(t):
        return y + h * (t - low) / (high - low)
    c.path([(x - w / 2, y), (x - w / 2, y + h * 1.04), (x + w / 2, y + h * 1.04), (x + w / 2, y)], width=0.7,
           fill="white")
    c.circle((x, y - 0.6 * w), 0.95 * w, width=0.7, fill=RED)
    c.segment((x, y - 0.3 * w), (x, at(value)), color=RED, width=2.2)
    for t in ticks:
        c.segment((x + side * w / 2, at(t)), (x + side * 1.2 * w, at(t)), width=0.5)
        if words:
            c.label((x + side * 1.2 * w, at(t)), f"{t:g}", pos="left" if side < 0 else "right", size="footnotesize",
                    tick=True)
    return at


# ------------------------------------------------------------------------------------------ Section 3.2: the enthalpy
R = 8.314462618                                        # J/(mol K)
T25 = 298.15                                           # K
DH_SODA = dh({"NaHCO3(cr)": 1, "H+(aq)": 1}, {"Na+(aq)": 1, "CO2(g)": 1, "H2O(l)": 1})
N_SODA = 0.200                                         # mol
Q_OPEN = N_SODA * DH_SODA                              # kJ, the heat that goes in at constant pressure
W_OPEN = -N_SODA * R * T25 / 1000                      # kJ, the work of the air on the system
DU_SODA = Q_OPEN + W_OPEN
assert (round(Q_OPEN, 2), round(W_OPEN, 2), round(DU_SODA, 2)) == (6.27, -0.50, 5.77)
DH_LIQUID, DH_VAPOUR = hf("H2O(l)"), hf("H2O(g)")
assert (DH_LIQUID, DH_VAPOUR, round(DH_VAPOUR - DH_LIQUID, 2)) == (-285.83, -241.82, 44.01)
DCP_WATER = cp("H2O(l)") - cp("H2(g)") - cp("O2(g)") / 2
assert round(DCP_WATER * 75 / 1000, 1) == 2.4


def step(c, x0, x1, y, words=None, pos="above", **kw):
    """A level of an energy ladder, with its words above or below the middle of the line."""
    c.segment((x0, y), (x1, y), color=SYSTEM, width=1.6)
    if words:
        c.label(((x0 + x1) / 2, y), words, pos=pos, gap=3, **kw)
