"""P2, Chapter 8, fig:pro-down-the-halogens. The bond of HF, HCl, HBr and HI, and how readily each gives its proton to water."""

import math

from _p2_08 import ACID, BASE

from chb.figlib import FULL, figure, tint

# cox1989, at 298.15 K: the enthalpy of formation (kJ/mol) and the entropy (J/(K mol)) of X(g), HX(g) and X-(aq)
H, H2, T = 217.998, 130.680, 298.15
DATA = {"F": ((79.38, 158.751), (-273.30, 173.779), (-335.35, -13.8)),
        "Cl": ((121.301, 165.190), (-92.31, 186.902), (-167.080, 56.60)),
        "Br": ((111.87, 175.018), (-36.29, 198.700), (-121.41, 82.55)),
        "I": ((106.76, 180.787), (26.50, 206.590), (-56.78, 106.45))}
BOND = {x: H + a[0] - m[0] for x, (a, m, _) in DATA.items()}
FREE = {x: -((i[0] - m[0]) - T * (i[1] - m[1]) / 1000) for x, (_, m, i) in DATA.items()}     # released, HX(g) to the ions
assert [round(v) for v in BOND.values()] == [571, 432, 366, 298] and [round(v) for v in FREE.values()] == [6, 36, 50, 53]
assert abs(math.log10(math.e) * 1000 * FREE["Cl"] / (8.314463 * T) - 6.29) < 0.01


@figure("p2-08-down-the-halogens", size=(FULL, 2.3), kind="graph", panels=2, aspect="auto",
        alt="Two bar charts for hydrogen fluoride, chloride, bromide and iodide. Left: the energy of the bond falls from "
            "571 to 432, 366 and 298 kilojoules in each mole. Right: the Gibbs energy that is released when the gas gives "
            "its proton to water grows from 6 to 36, 50 and 53 kilojoules in each mole.")
def down_the_halogens(left, right):
    for c, data, top, col, words in ((left, BOND, 640, BASE, "energy of the bond, kJ/mol"),
                                          (right, FREE, 64, ACID, "Gibbs energy released in water, kJ/mol")):
        for k, (x, v) in enumerate(data.items()):
            c.path([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, v / top), (k - 0.3, v / top)], closed=True, color=col, width=0.8,
                   fill=tint(col, 0.45))
            c.label((k, v / top), f"{v:.0f}", pos="above", gap=2)
            c.label((k, 0), f"\\mathrm{{H{x}}}", pos="below", gap=4)
        c.segment((-0.5, 0), (3.5, 0), width=0.9)
        c.text((-0.5, 1.1), words, pos="right", gap=0, tick=True)
        c.view(-0.6, 3.6, -0.16, 1.18)
