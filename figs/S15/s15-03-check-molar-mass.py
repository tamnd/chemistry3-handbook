"""S15, Chapter 3, fig:tbl-check-molar-mass. A sum for Mg(OH)2 with one mistake."""

from _s15 import page, table
from _s15_03 import molar

from chb.figlib import figure

W = 4.77
assert f"{molar({'Mg': 1, 'O': 2, 'H': 1}):.2f}" == "57.32"   # the mistake of the drawing: one H and not two
assert f"{molar({'Mg': 1, 'O': 2, 'H': 2}):.2f}" == "58.33"


@figure("s15-03-check-molar-mass", size=(W, 1.6), kind="drawing",
        alt="A table with the columns atom, how many, each, together. Mg: 1, 24.31, 24.31. O: 2, 16.00, 32.00. H: 1, 1.008, 1.008. The sum says 57.32.")
def f(c):
    page(c, W, 1.6)
    rows = [[r"$\mathrm{Mg}$", "1", "24.31", "24.31"], [r"$\mathrm{O}$", "2", "16.00", "32.00"], [r"$\mathrm{H}$", "1", "1.008", "1.008"],
            [r"$\mathrm{Mg(OH)_2}$", None, None, "57.32"]]
    table(c, 0.3, 3.85, (2.6, 2.4, 3.0, 3.5), rows, heads=["atom", "how many", "each, g/mol", "together, g/mol"], high=0.72, head=0.62)
