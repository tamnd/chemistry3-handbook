"""Shared by the figures of P1, Chapter 8, Section 8.5: electronegativities, and the five properties of the first four rows.

Electronegativities on the scales of Pauling (Allred 1961, 10.1016/0022-1902(61)80142-5) and of Allen (1989,
10.1021/ja00207a003, and later papers): read in the element pages of PubChem on 2026-12-22. The papers were not read.
"""

from _p1_08 import FIRST, RADIUS, slater
from _p1_08_take import TAKES

PAULING = {"H": 2.20, "Li": 0.98, "Be": 1.57, "B": 2.04, "C": 2.55, "N": 3.04, "O": 3.44, "F": 3.98, "Na": 0.93, "Mg": 1.31,
           "Al": 1.61, "Si": 1.90, "P": 2.19, "S": 2.58, "Cl": 3.16, "K": 0.82, "Ca": 1.00, "Ga": 1.81, "Ge": 2.01, "As": 2.18,
           "Se": 2.55, "Br": 2.96, "Kr": 3.00, "Rb": 0.82, "Sr": 0.95, "In": 1.78, "Sn": 1.96, "Sb": 2.05, "Te": 2.1, "I": 2.66,
           "Xe": 2.60, "Cs": 0.79, "Ba": 0.89, "Tl": 1.62, "Pb": 2.33, "Bi": 2.02, "Po": 2.0, "At": 2.2}
ALLEN = {"H": 2.300, "He": 4.160, "Li": 0.912, "Be": 1.576, "B": 2.051, "C": 2.544, "N": 3.066, "O": 3.610, "F": 4.193, "Ne": 4.787,
         "Na": 0.869, "Mg": 1.293, "Al": 1.613, "Si": 1.916, "P": 2.253, "S": 2.589, "Cl": 2.869, "Ar": 3.242, "K": 0.734,
         "Ca": 1.034, "Ga": 1.756, "Ge": 1.994, "As": 2.211, "Se": 2.424, "Br": 2.685, "Kr": 2.966, "Rb": 0.706, "Sr": 0.963,
         "In": 1.656, "Sn": 1.824, "Sb": 1.984, "Te": 2.158, "I": 2.359, "Xe": 2.582, "Cs": 0.659, "Ba": 0.881, "Tl": 1.789,
         "Pb": 1.854, "Bi": 2.01, "Po": 2.19, "At": 2.39}
# the scale of Allen is the mean price of the outer electrons; where they all sit in one s orbital, this is the first price
for _s in ("He", "Li", "Be", "Na", "Mg", "K", "Ca"):
    assert abs(FIRST[_s] * 2.300 / FIRST["H"] - ALLEN[_s]) < 0.006
ROW3 = ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar")
FIVE = (("radius", "pm", [RADIUS[s] for s in ROW3], 0), (r"Z_\mathrm{eff}", "", [slater(z)[2] for z in range(11, 19)], 2),
        (r"E_\mathrm{i}", "eV", [FIRST[s] for s in ROW3], 1), (r"E_\mathrm{ea}", "eV", [TAKES[s] for s in ROW3], 1),
        (r"\chi", "", [PAULING.get(s) for s in ROW3], 2))
