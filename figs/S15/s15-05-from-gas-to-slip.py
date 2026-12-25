"""S15, Chapter 5, fig:pct-from-gas-to-slip. 1.00 g of dish A: from the grams of the two gases to the grams of C, H and O."""

from _s15 import MARK, page, table
from _s15_05 import shares

from chb.figlib import FULL, figure

C, H = shares({"C": 1, "O": 2})["C"], shares({"H": 2, "O": 1})["H"]
assert (f"{C:.1f}", f"{H:.1f}") == ("27.3", "11.2")
c1, h1 = round(0.273 * 1.47, 3), round(0.112 * 0.60, 3)
assert (c1, h1, round(1 - c1 - h1, 3)) == (0.401, 0.067, 0.532)


@figure("s15-05-from-gas-to-slip", size=(FULL, 1.55), kind="drawing",
        alt="A table with three lines. 1.47 g of CO2, 27.3 percent of it is C, gives 0.401 g of C. 0.60 g of H2O, 11.2 percent of it is H, gives 0.067 g of H. 1.00 g of the crumb, minus C and H, leaves 0.532 g of O.")
def f(c):
    page(c, FULL, 1.55)
    rows = [(r"$1.47\ \mathrm{g}\ \text{of}\ \mathrm{CO_2}$", r"27.3\,\% of it is C", "0.401 g of C", r"40.1\,\%"),
            (r"$0.60\ \mathrm{g}\ \text{of}\ \mathrm{H_2O}$", r"11.2\,\% of it is H", "0.067 g of H", r"6.7\,\%"),
            ("1.00 g of the crumb", "minus the C and the H", "0.532 g of O", r"53.2\,\%")]
    table(c, 0.2, 3.75, (3.6, 4.1, 3.0, 2.2), rows, heads=("weighed", "the sum", "in the crumb", "the slip"), high=0.95, head=0.65, colours=[None, None, MARK])
