"""Shared by the figures of the two labs of F3, Chapter 6: the simulated foil, its budget, and the weights of three oxides.

The four sheets are simulated with a fixed seed: foil that is 15.0 micrometres thick and differs by 1 percent from sheet to sheet, sides that miss
300 mm by up to 1 mm, a scale that shows 1.2 percent too much, and air between the folded layers. The limits of the budget are guesses, and the
density is that of [@nistattenuation2026]. The atomic weights are the intervals of elements.yaml.
"""

from math import hypot, sqrt
from pathlib import Path
from random import Random

import yaml

ROOT = Path(__file__).resolve().parents[2]
RHO = 2.699                                            # g/cm3
G = Random(6)
SHEETS = []
for _ in range(4):
    _t, _a, _b = 15.0 * (1 + G.gauss(0, 0.01)), 30.0 + G.uniform(-0.1, 0.1), 30.0 + G.uniform(-0.1, 0.1)
    SHEETS.append((round(RHO * _t * 1e-4 * _a * _b * 1.012, 2), round(_a, 1), round(_b, 1)))
THICK = [1e4 * m / (RHO * a * b) for m, a, b in SHEETS]            # micrometres
MEAN_T = sum(THICK) / 4

# The budget of one sheet, in percent of the thickness.
U = {"scale": 2 / sqrt(3), "density": 0.5 / sqrt(3), "cuts": sqrt(2) * 100 * 0.1 / 30 / sqrt(3), "ruler": 2 * 100 * 0.05 / 30 / sqrt(3),
     "steps": 100 * sqrt(2) * 0.01 / sqrt(12) / SHEETS[0][0]}
TOTAL = sqrt(sum(u * u for u in U.values()))

LAYERS = 256
HEIGHT = 4.5                                           # mm, simulated
U_RULER = 0.5 / sqrt(3)                                # mm
FOLDED = 1000 * HEIGHT / LAYERS
P_ONE = 100 * U_RULER / (64 * MEAN_T / 1000)
P_FOUR = 100 * U_RULER / HEIGHT

if __name__ == "__main__":
    print(SHEETS, [f"{t:.2f}" for t in THICK], MEAN_T, U, TOTAL, TOTAL * MEAN_T / 100)
    print(FOLDED, P_ONE, P_FOUR, FOLDED * P_FOUR / 100, 64 * MEAN_T / 1000, 256 * MEAN_T / 1000, MEAN_T * 1e-4 / (26.982 / RHO / 6.02214e23) ** (1 / 3))
    print(hypot(U["scale"], 0), sqrt(sum(u * u for k, u in U.items() if k != "scale")))


def interval(symbol):
    """The middle of the interval of an atomic weight, and its standard uncertainty."""
    table = yaml.safe_load((ROOT / "elements.yaml").read_text(encoding="utf-8"))
    lo, hi = next([float(x) for x in e["weight"]["interval"]] for e in table if e["symbol"] == symbol)
    return (lo + hi) / 2, (hi - lo) / sqrt(12)


W = {s: interval(s) for s in ("H", "C", "O", "Pb")}


def molecule(**atoms):
    """The weight of a molecule, its u with one cause for each element, and the false u with one cause for each atom."""
    m = sum(q * W[s][0] for s, q in atoms.items())
    return m, sqrt(sum((q * W[s][1]) ** 2 for s, q in atoms.items())), sqrt(sum(q * W[s][1] ** 2 for s, q in atoms.items()))


CO2, H2O, PBO, SUGAR = molecule(C=1, O=2), molecule(H=2, O=1), molecule(Pb=1, O=1), molecule(C=6, H=12, O=6)
assert f"{CO2[0]:.4f} {CO2[1]:.5f} {CO2[2]:.5f}" == "44.0094 0.00072 0.00065"
assert f"{H2O[0]:.5f} {H2O[1]:.5f} {H2O[2]:.5f}" == "18.01535 0.00026 0.00024"
assert f"{PBO[0]:.2f} {PBO[1]:.2f} {100 * PBO[1] / PBO[0]:.2f}" == "223.04 0.52 0.23"
assert f"{SUGAR[0]:.3f} {SUGAR[1]:.4f} {SUGAR[2]:.4f}" == "180.156 0.0038 0.0015"
if __name__ == "__main__":
    print(W, CO2, H2O, PBO, SUGAR)
