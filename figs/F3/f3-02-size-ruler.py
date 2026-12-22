"""F3, Chapter 2, fig:usi-size-ruler. Concentrations in water on a ruler of powers of ten, from water itself to one molecule in a litre."""

import csv
from math import log10
from pathlib import Path

from _f3_02 import GOOD, MMOL, POINT

from chb.figlib import FULL, figure

with (Path(__file__).resolve().parents[2] / "data/P2/sea-water-reference/extract/composition.csv").open(encoding="utf-8") as f:
    SEA = {r["solute"]: r for r in csv.DictReader(f)}
CHLORIDE = 35.165 * 1.025 * float(SEA["Cl-"]["mass_fraction"]) / float(SEA["Cl-"]["molar_mass_g_per_mol"])     # g/kg times kg/L
PLACES = ((997.05 / 18.015, "water itself", "55 mol/L", 1), (CHLORIDE, "chloride", "0.56 mol/L", 2), (5.5507e-3, "glucose", "5.6 mmol/L", 1),
          (MMOL["NO3"] / 1000, "nitrate", "39 µmol/L", 2), (0.010 / 74.922 / 1000, "arsenic", "0.13 µmol/L", 1),
          (1 / 6.02214076e23, "one molecule", "in one litre", 1))
assert [f"{p[0]:.2g}" for p in PLACES] == ["55", "0.56", "0.0056", "3.9e-05", "1.3e-07", "1.7e-24"]
assert f"{0.010 / 74.922 / 1000 * 6.02214076e23:.1e} {997.05 / 18.015 / (0.010 / 74.922 / 1000):.1e}" == "8.0e+16 4.1e+08"


@figure("f3-02-size-ruler", size=(FULL, 1.9), kind="graph",
        alt="A ruler with powers of ten from ten to the minus 24 at the left to 100 moles in a litre at the right. Points: one molecule in a "
            "litre at the left end; the limit for arsenic, 0.13 micromole; nitrate in a river, 39 micromoles; glucose in blood, 5.6 "
            "millimoles; chloride in the sea, 0.56 mole; and water itself, 55 moles.")
def size_ruler(c):
    u = 0.66
    c.segment((-24.5 * u, 0), (2.5 * u, 0), width=0.9)
    for k in range(-24, 3):
        c.segment((k * u, 0), (k * u, -0.25 if k % 3 == 0 else -0.13), width=0.7)
        if k % 3 == 0:
            c.text((k * u, -0.65), "1" if k == 0 else f"$10^{{{k}}}$", pos="center", size="footnotesize")
    c.text((-11 * u, -1.3), "moles in a litre", pos="center")
    for value, name, words, level in PLACES:
        x, y = log10(value) * u, 1.4 * level - 0.7
        c.segment((x, 0), (x, y), color=GOOD, width=0.7)
        c.point((x, 0), color=POINT, r=2.6)
        c.text((x, y + 0.85), name, pos="center", color=GOOD, size="footnotesize")
        c.text((x, y + 0.3), words, pos="center", size="footnotesize")
