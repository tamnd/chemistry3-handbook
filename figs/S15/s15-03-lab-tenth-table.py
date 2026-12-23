"""S15, Chapter 3, fig:tbl-lab-tenth-table. The table of the home lab with two empty columns."""

from _s15 import page, table
from _s15_03 import N_A, TEN, sci

from chb.figlib import FULL, figure

TENTH = {"salt": "5.84", "sugar": "34.2", "baking soda": "8.40", "water": "1.80"}
assert all(abs(float(g) - TEN[name][0] / 10) < 0.05 * 0.7 for name, g in TENTH.items())


@figure("s15-03-lab-tenth-table", size=(FULL, 1.75), kind="drawing",
        alt="A table. Salt: 0.10 mol is 5.84 g. Sugar: 34.2 g. Baking soda: 8.40 g. Water: 1.80 g. Each line has 0.10 mol and 6.02 times ten to the 22 particles. The last two columns, your mass and your height, are empty.")
def f(c):
    page(c, FULL, 1.75)
    rows = [[name, f"{TENTH[name]} g", "0.10 mol", "$" + sci(0.10 * N_A) + "$", None, None] for name in TENTH]
    table(c, 0.2, 4.25, (2.3, 2.1, 1.9, 2.55, 2.1, 2.1), rows, heads=["substance", "to weigh", "moles", "particles", "your mass", "your height"],
          high=0.78, head=0.66)
