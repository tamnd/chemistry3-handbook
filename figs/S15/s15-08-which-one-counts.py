"""S15, Chapter 8, fig:yld-which-one-counts. Two reagents, two promises, and the smaller one counts."""

from _s15 import MARK, STRUT, page, table
from _s15_08 import M

from chb.figlib import FULL, figure

A, B = 1.11 / M["CaCl2"], 2.00 / M["Na2CO3"]
assert f"{A:.4f} {B:.4f} {A * M['CaCO3']:.2f} {B * M['CaCO3']:.2f}" == "0.0100 0.0189 1.00 1.89"


@figure("s15-08-which-one-counts", size=(FULL, 1.5), kind="drawing",
        alt="A table with two rows. 1.11 g of calcium chloride is 0.0100 mol and is enough for 1.00 g of chalk. 2.00 g of washing soda is 0.0189 mol and is enough for 1.89 g of chalk. The first row is marked: the smaller promise counts, 1.00 g.")
def f(c):
    page(c, FULL, 1.5)
    y = table(c, 0.2, 3.6, (4.3, 2.4, 2.6, 3.7), [[r"calcium chloride, CaCl$_2$", "1.11 g", "0.0100 mol", "1.00 g"], [r"washing soda, Na$_2$CO$_3$", "2.00 g", "0.0189 mol", "1.89 g"]],
              heads=("reagent", "mass", "moles", "enough for this much chalk"), high=0.8, head=0.65, colours=(MARK, None))
    c.text((6.7, y - 0.55), STRUT + "The smaller promise counts: 1.00 g of chalk.", color=MARK, size="large")
