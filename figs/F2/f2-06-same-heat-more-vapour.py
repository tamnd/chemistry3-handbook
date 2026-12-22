"""F2, Chapter 6, fig:bat-same-heat-more-vapour. Millilitres of ten solvents and of water that boil away in ten minutes with 94 W, from data/F2/solvent-table."""

import csv
import os

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2", "solvent-table", "extract", "solvents.csv")
HEAT = 25 * 2257.0                       # J, for 25 mL of water; this is 94 W during ten minutes
assert round(HEAT / 600) == 94
with open(PATH) as _file:
    ROWS = [("water", 25.0)] + [(r["name"], HEAT / 1000 / float(r["heat_of_vaporization_kJ_mol"]) * float(r["molar_mass_g_mol"]) / float(r["density_g_mL"]))
                                for r in csv.DictReader(_file)]
ROWS.sort(key=lambda r: r[1])
assert {n: round(v) for n, v in ROWS} == {"water": 25, "methanol": 61, "ethanol": 78, "2-propanol": 96, "dichloromethane": 125, "acetone": 134,
                                          "ethyl acetate": 155, "toluene": 159, "cyclohexane": 186, "diethyl ether": 210, "hexane": 233}


@figure("f2-06-same-heat-more-vapour", size=(FULL, 3.0), kind="graph",
        alt="Eleven bars from the shortest to the longest: water 25 mL, methanol 61, ethanol 78, 2-propanol 96, dichloromethane 125, acetone 134, ethyl acetate 155, toluene 159, "
            "cyclohexane 186, diethyl ether 210 and hexane 233 mL. The bar of hexane is nine times as long as that of water.")
def bars(c):
    c.view(0, 18, 0, 10.4)

    def x(v):
        return 4.6 + v / 250 * 12.6
    for i, (name, v) in enumerate(ROWS):
        y = 9.8 - 0.86 * i
        colour = COLD if name == "water" else HOT
        c.path([(x(0), y - 0.29), (x(v), y - 0.29), (x(v), y + 0.29), (x(0), y + 0.29)], closed=True, color=None, fill=tint(colour, 0.35))
        c.text((4.35, y), name, pos="left", gap=0, size="small")
        c.text((x(v) + 0.2, y), f"{v:.0f} mL", pos="right", gap=0, size="small")
    c.segment((x(0), 0.75), (x(0), 10.3), width=0.9)
    c.text((x(125), 0.25), "boils away in ten minutes with 94 W", gap=0, size="small")
