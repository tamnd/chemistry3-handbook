"""S15, Chapter 3, fig:tbl-sum-in-a-table. The molar mass of CaCO3 as a table."""

from _s15 import MARK, page, table
from _s15_03 import WALL, molar

from chb.figlib import figure

W = 5.03
PARTS = {"Ca": 1, "C": 1, "O": 3}
assert f"{molar(PARTS):.1f}" == "100.1"


@figure("s15-03-sum-in-a-table", size=(W, 1.6), kind="drawing",
        alt="A table with the columns atom, how many, each in g/mol, together in g/mol. Ca: 1, 40.08, 40.08. C: 1, 12.01, 12.01. O: 3, 16.00, 48.00. The last line gives the sum, 100.1.")
def f(c):
    page(c, W, 1.6)
    rows = [[rf"$\mathrm{{{s}}}$", str(n), f"{WALL[s]:.2f}", f"{n * WALL[s]:.2f}"] for s, n in PARTS.items()]
    rows.append([r"$\mathrm{CaCO_3}$", None, None, r"$\mathbf{100.1}$"])
    table(c, 0.4, 3.85, (2.6, 2.6, 3.4, 3.4), rows, heads=["atom", "how many", "each, g/mol", "together, g/mol"], high=0.72, head=0.62,
          colours=[None, None, None, MARK])
