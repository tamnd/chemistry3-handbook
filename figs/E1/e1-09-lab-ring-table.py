"""E1, Chapter 9, fig:scl-lab-table. What three waters can leave behind, computed, and three empty columns for the reader."""

import math

from _e1 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

DROP, SPOON, MOLE, DEEP = 0.05, 5.0, 100.09, 0.25           # mL, mL, g/mol, depth of the pool in cm
K_H = 10 ** -1.47                                           # mol/L of carbon dioxide in water under 1 bar at 25 °C, as in P2 Chapter 10
CASES = (("tap water", 250), ("a bottled water", 200), ("rain", 0))
FULL_DROP = DROP * K_H * 1000                               # micromoles of the gas that one drop of vinegar can hold
spoon = 250 * SPOON / 1000 / MOLE * 1000                    # micromoles of stone
across = 2 * (SPOON / DEEP / math.pi) ** 0.5                # cm, a round pool
round_it = math.pi * across                                 # cm, its edge; a drop covers 1 cm of it
assert (round(FULL_DROP, 1), round(spoon, 1), round(across), round(round_it), round(spoon / round_it, 1)) == (1.7, 12.5, 5, 16, 0.8)
assert round(250 * SPOON / 1000 / round_it, 2) == 0.08 and round(49 * DROP / 1000, 3) == 0.002    # mg below the drop; mg that a drop of water takes
ROWS = []
for name, hard in CASES:
    mg = hard * SPOON / 1000
    ROWS.append([name, f"{hard} mg/L" if hard else "nearly 0", f"{mg:.2f} mg" if hard else "nearly 0", "", "", ""])
assert [r[2] for r in ROWS] == ["1.25 mg", "1.00 mg", "nearly 0"]


@figure("e1-09-lab-ring-table", size=(FULL, 1.1), kind="graph",
        alt="A table with three rows. Tap water with a hardness of 250 mg/L leaves 1.25 mg of stone from a teaspoon. A bottled water with 200 mg/L "
            "leaves 1.00 mg. Rain leaves nearly nothing. Three columns are empty: your ring, after a drop of water, after a drop of vinegar.")
def table(c):
    page(c, FULL, 1.1)
    Table(c, ROWS, head=["water", "hardness", "stone, 5 mL", "your ring", "after water", "after vinegar"], widths=(2.8, 2.0, 2.0, 2.0, 2.1, 2.3), height=0.62,
          at=(0.03, 2.62), align="left", pad=0.12)
