"""F2, Chapter 5, fig:mak-three-views. The solution of the chapter in three views: a clear liquid, ions in water, and the concentration."""

import random

from _f2_05 import PALE, STEEL, WATER

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

C, V = 0.150, 0.250
PER_PAIR = (0.250 - 0.0375 * 0.0167) * 998.2 / 18.015 / (C * V)      # water molecules for each pair of ions
assert 365 < PER_PAIR < 372
ch.conserved({"NaCl": 1}, {"Na+": 1, "Cl-": 1})


@figure("f2-05-three-views-solution", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of salt water. What you see: a bottle with a clear liquid. What the particles do: sodium ions and chloride ions, three of each, move apart from each other between a few "
            "molecules of water. What the symbols say: c is n over V, 0.0375 moles over 0.250 litres, 0.150 moles per litre.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(2.4, 1.0), (7.6, 1.0), (7.6, 5.4), (2.4, 5.4)], closed=True, color=None, fill=PALE)
    see.segment((2.4, 5.4), (7.6, 5.4), color=WATER, width=0.8)
    see.path([(4.0, 8.0), (4.0, 7.2), (2.4, 6.2), (2.4, 1.0), (7.6, 1.0), (7.6, 6.2), (6.0, 7.2), (6.0, 8.0)], width=1.1)
    see.rounded_rect(3.8, 7.8, 6.2, 8.7, 0.12, fill=STEEL, width=0.8)
    rng, spots = random.Random(12), []
    kinds = ["Cl-"] * 3 + ["Na+"] * 3 + ["H2O"] * 9
    size = {"Cl-": 0.95, "Na+": 0.75, "H2O": 0.85}
    for k in kinds:
        while True:
            p = (rng.uniform(1.1, 8.9), rng.uniform(1.1, 8.3))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (size[k] + size[m] + 0.12) ** 2 for q, m in spots):
                spots.append((p, k))
                break
    for p, k in spots:
        ch.molecule(do, p, k, r={"Cl-": 0.85, "Na+": 0.62, "H2O": 0.45}[k], turn=rng.uniform(0, 360) if k == "H2O" else 0, show="mark" if k == "H2O" else "symbol")
    symbols.text((5, 7.2), r"$c = \dfrac{n}{V}$", gap=0)
    symbols.text((5, 4.6), r"$c = \dfrac{0.0375\ \mathrm{mol}}{0.250\ \mathrm{L}}$", gap=0)
    symbols.text((5, 2.2), r"$c = 0.150\ \mathrm{mol/L}$", gap=0)
