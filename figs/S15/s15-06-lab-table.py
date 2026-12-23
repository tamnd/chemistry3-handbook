"""S15, Chapter 6, fig:lou-lab-table. The table of the home lab with one invented run and a column for the reader."""

from _s15 import MARK, page, table
from _s15_06 import M

from chb.figlib import FULL, figure

LOST = 122.31 - 119.78
assert f"{LOST:.2f}" == "2.53" and f"{LOST - 0.06:.2f}" == "2.47" and f"{5.04 / M['NaHCO3'] * M['CO2']:.2f}" == "2.64"
ROWS = (("baking soda", "5.04 g"), ("first cup before", "122.31 g"), ("first cup after", "119.78 g"), ("first cup has lost", "2.53 g"), ("blank cup has lost", "0.06 g"),
        ("the gas: 2.53 g less 0.06 g", "2.47 g"), ("the sum says", "2.64 g"))


@figure("s15-06-lab-table", size=(FULL, 2.05), kind="drawing",
        alt="A table with an invented run and an empty column for your numbers. Baking soda 5.04 g. First cup before 122.31 g, after 119.78 g, lost 2.53 g. Blank cup lost 0.06 g. The gas 2.47 g. The sum says 2.64 g.")
def f(c):
    page(c, FULL, 2.05)
    table(c, 0.2, 5.05, (5.7, 3.7, 3.7), [[*r, None] for r in ROWS], heads=("what", "an invented run", "yours"), high=0.6, head=0.62, colours=(None, None, None, None, None, MARK, MARK))
