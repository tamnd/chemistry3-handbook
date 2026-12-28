"""B3, Chapter 9, fig:rbs-check-bill. Three bills for a chain of 300 amino acids; one is right."""

from _b3 import page, table
from chb.figlib import FULL, figure

BILLS = ((300, 300, 300, 0), (600, 300, 300, 0), (600, 300, 300, 300))


@figure("b3-09-check-count-the-bonds", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with three bills for a chain of 300 amino acids. A: loading 300, test 300, shift 300, joining 0, sum 900. B: loading 600, test 300, shift 300, joining 0, sum 1200. C: loading 600, test 300, shift 300, joining 300, sum 1500.")
def bills(c):
    page(c, FULL, 1.75)
    rows = [["phosphate bonds for", "bill A", "bill B", "bill C"]]
    for k, name in enumerate(("loading", "the test in place A", "the shift", "the bond between two amino acids")):
        rows.append([name] + [str(b[k]) for b in BILLS])
    rows.append(["sum"] + [f"{sum(b)}" for b in BILLS])
    table(c, 0.6, 4.2, (6.2, 2.0, 2.0, 2.0), rows, 0.66)
