"""T3, Chapter 10, fig:lca-atoms-first. The first pass of the milestone, atoms on paper."""

from _t3 import GONE, MASS, block, heap, page, ruler, says, words
from _t3_10 import NEW, OLD

from chb.figlib import figure


@figure("t3-10-atoms-first", size=(5.3, 3.1), kind="graph",
        alt="Two heaps beside one block of product each. Older road: 40.1 percent of the formulas end in the product, and 1.50 kilograms are left over for one kilogram. Road of 1992: 77.5 percent, and 0.29 kilograms.")
def fig(c):
    page(c, 5.3, 3.1)
    for x, t, r in ((3.4, "older road", OLD), (10.1, "road of 1992", NEW)):
        words(c, x, 7.3, t)
        words(c, x, 6.75, f"atom economy {100 * r['ae']:.1f}\\%")
        block(c, x - 2.2, 2.6, 1.0, 0.05, 0.36, cols=5)
        heap(c, x + 1.4, 2.6, 1 / r["ae"] - 1, 0.05, 0.36, base=8 if t[0] == "o" else 3)
        words(c, x - 1.3, 2.1, "1.00 kg", colour=MASS)
        words(c, x + 1.4, 2.1, f"{1 / r['ae'] - 1:.2f} kg", colour=GONE)
    ruler(c, 0.4, 0.9, "50 g", 0.36)
    says(c, 13.2, 0.45, "computed from the formulas, on paper")
