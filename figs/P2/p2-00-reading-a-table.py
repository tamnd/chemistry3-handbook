"""P2, Constants and numbers, fig:p2-reading-a-table. Five rows of the table of this volume, and what each entry means."""

import os

import yaml

from chb.figlib import FULL, figure, table

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "thermo", "nbs270.yaml"), encoding="utf-8") as f:
    SPECIES = yaml.safe_load(f)["species"]
NAMES = [("H2O(l)", "water, liquid"), ("H2O(g)", "water, gas"), ("H2O2(l)", "hydrogen peroxide"), ("O2(g)", "oxygen, gas"),
         ("H+(aq)", "hydrogen ion in water")]


def minus(v) -> str:
    return f"{v}".replace("-", "−")


ROWS = [[name, minus(SPECIES[k]["dfH"]), minus(SPECIES[k]["dfG"]), minus(SPECIES[k]["S"])] for k, name in NAMES]
assert ROWS[0][1:] == ["−285.83", "−237.13", "69.91"]

ALT = ("A table with five rows, water as a liquid and as a gas, hydrogen peroxide, oxygen gas and the hydrogen ion in water, and "
       "columns for enthalpy of formation, Gibbs energy of formation and entropy. Notes beside the rows: the state matters; an "
       "element has zero here, and its entropy is not zero; zero by choice.")
W = [3.9, 1.9, 1.9, 1.6]


@figure("p2-00-reading-a-table", size=(FULL, 1.9), aspect="auto", kind="drawing", alt=ALT)
def reading(c):
    t = table.Table(c, ROWS, head=["substance", "$\\Delta_f H^\\circ$", "$\\Delta_f G^\\circ$", "$S^\\circ$"], widths=W, height=0.62,
                    align=["left", "right", "right", "right"])
    x = sum(W) + 0.25
    c.path([(x - 0.1, t.y(0) + 0.2), (x, t.y(0) + 0.2), (x, t.y(1) - 0.2), (x - 0.1, t.y(1) - 0.2)], color="accent", width=0.9)
    c.text((x + 0.15, (t.y(0) + t.y(1)) / 2), "the state matters", pos="right", color="accent", size="small", gap=0)
    c.text((x + 0.15, t.y(3) + 0.17), "an element: two zeros,", pos="right", color="accent", size="small", gap=0)
    c.text((x + 0.15, t.y(3) - 0.17), "but not the entropy", pos="right", color="accent", size="small", gap=0)
    c.text((x + 0.15, t.y(4)), "zero by choice", pos="right", color="accent", size="small", gap=0)
    c.view(-0.05, x + 3.7, t.bottom - 0.1, 0.1)
