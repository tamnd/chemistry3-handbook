"""E1, Chapter 9, fig:scl-lab-table. What three waters can leave behind, computed, and two empty columns for the reader."""

from _e1 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

DROP, SPOON, MOLE, LITRES = 0.05, 5.0, 100.09, 24.05        # mL, mL, g/mol, L/mol at 20 °C and 1 atm
K_H = 10 ** -1.47                                           # mol/L of carbon dioxide in water under 1 bar at 25 °C, as in P2 Chapter 10
CASES = (("tap water", 250), ("a bottled water", 200), ("rain", 0))
FULL_DROP = DROP * K_H * 1000                               # micromoles of the gas that one drop of vinegar can hold
one, spoon = 250 * DROP / 1000 / MOLE * 1000, 250 * SPOON / 1000 / MOLE * 1000    # micromoles of stone
assert (round(FULL_DROP, 1), round(one, 2), round(spoon, 1)) == (1.7, 0.12, 12.5)
ROWS = []
for name, hard in CASES:
    mg = hard * SPOON / 1000
    gas = mg / MOLE * LITRES
    ROWS.append([name, f"{hard} mg/L" if hard else "nearly 0", f"{mg:.1f} mg" if hard else "nearly 0", f"{gas:.1f} mL" if hard else "nearly 0", "", ""])
assert [r[2:4] for r in ROWS] == [["1.2 mg", "0.3 mL"], ["1.0 mg", "0.2 mL"], ["nearly 0", "nearly 0"]]


@figure("e1-09-lab-ring-table", size=(FULL, 1.1), kind="graph",
        alt="A table with three rows. Tap water with a hardness of 250 mg/L leaves 1.2 mg of stone from a teaspoon and can give 0.3 mL of gas. A bottled water "
            "with 200 mg/L leaves 1.0 mg and gives 0.2 mL. Rain leaves nearly nothing. The columns for your ring and your bubbles are empty.")
def table(c):
    page(c, FULL, 1.1)
    Table(c, ROWS, head=["water", "hardness", "stone, 5 mL", "gas at most", "your ring", "bubbles?"], widths=(2.9, 2.1, 2.2, 2.2, 2.0, 1.8), height=0.62,
          at=(0.03, 2.62), align="left", pad=0.12)
