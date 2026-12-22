"""P1, Constants and units, fig:p1-reading-a-value. An exact constant, and a measured one with its uncertainty in brackets.

The edge a of the cell of silicon is the CODATA 2022 value of data/P1/silicon-cell."""

import csv
import os

from chb.figlib import FULL, figure

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P1", "silicon-cell", "extract", "codata-2022.csv")
with open(DATA, encoding="utf-8") as f:
    ROW = {r["quantity"]: r for r in csv.DictReader(f)}["a"]
assert ROW["value"] == "5.431020511" and float(ROW["u"]) == 89e-9 and ROW["unit"] == "1e-10 m"

ALT = ("Two values. First the Avogadro constant, 6.02214076 times 10 to the 23 per mole, with the note: exact by definition, so no "
       "brackets. Then the edge of the cell of silicon, 5.431020511 with 89 in brackets, times 10 to the minus 10 metres. A mark "
       "shows that the 89 belongs to the last two digits, 11.")


@figure("p1-00-reading-a-value", size=(FULL, 1.3), aspect="auto", kind="drawing", alt=ALT)
def reading(c):
    c.label((0, 3.2), r"N_\mathrm{A} = 6.022\,140\,76 \times 10^{23}\ \mathrm{mol^{-1}}", pos="right")
    c.text((7.0, 3.2), "exact by definition, so no brackets", pos="right", color="accent", size="small", gap=0)
    c.label((0, 1.6), r"a = 5.431\,020\,511(89) \times 10^{-10}\ \mathrm{m}", pos="right")
    c.text((7.0, 1.6), "measured: the edge of the silicon cell", pos="right", color="accent", size="small", gap=0)
    c.path([(2.46, 1.05), (2.46, 0.85), (3.22, 0.85), (3.22, 1.05)], color="accent", width=0.9)
    c.text((2.7, 0.35), "the last two digits, 11, are sure to about 89", pos="right", size="small", color="accent", gap=0)
    c.view(-0.1, 14.0, 0, 3.8)
