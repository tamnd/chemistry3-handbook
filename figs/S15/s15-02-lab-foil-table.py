"""S15, Chapter 2, fig:doz-lab-foil-table. The table of the lab, with one invented line."""

from _s15 import MARK, page, table
from _s15_02 import N_A

from chb.figlib import FULL, figure

FOUR = 1.72                                         # g, invented
ONE = round(FOUR / 4, 3)
MOL, THICK = ONE / 26.98, ONE / 2.70 / 100          # mol, cm
LAYERS = THICK * 1e7 / 0.255
assert ONE == 0.43 and round(MOL, 4) == 0.0159 and round(MOL * N_A / 1e21, 1) == 9.6 and round(THICK * 1e4) == 16 and 6.0e4 < LAYERS < 6.4e4


@figure("s15-02-lab-foil-table", size=(FULL, 1.95), kind="drawing",
        alt="A table with seven columns: who, four pieces, one piece, moles, atoms, thickness and layers. The first line is marked as invented: 1.72 g, 0.430 g, 0.0159 mol, "
            "9.6 times ten to the 21, 16 µm, about 60,000. Under it a line for your guess and two lines for your numbers are empty.")
def lab(c):
    page(c, FULL, 1.95)
    e = ("",) * 6
    table(c, 0.05, 4.85, (2.0, 1.75, 1.8, 1.95, 2.1, 1.75, 1.95),
          [("invented", "1.72 g", "0.430 g", "0.0159 mol", r"$9.6 \times 10^{21}$", "16 µm", "60,000"), ("your guess", *e), ("piece 1", *e), ("mean of 4", *e)],
          heads=("", "four pieces", "one piece", "moles", "atoms", "thickness", "layers"), high=0.95, head=0.85, colours=(MARK, None, None, None))
