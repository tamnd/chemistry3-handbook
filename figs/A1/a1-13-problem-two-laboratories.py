"""A1, Chapter 13, fig:ubg-problem-two. Three laboratories and one box of tablets."""

from _a1_13 import ANALYTE, IODINE, PRODUCT, STRUT, W, graph, page, whisker
from chb.figlib import FULL, figure

H = 1.95


@figure("a1-13-problem-two-laboratories", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three bars on one axis in milligrams. Laboratory A: 496 with 8 to each side. B: 487 with 6. C: 484 with 4. The bars of A and C touch at 488.")
def two(c):
    page(c, FULL, H)
    f = graph(c, (476, 508), (0, 4), (2.0, 1.15, W - 0.4, 4.6), "vitamin C in one tablet, in mg", "", range(476, 509, 4), [1, 2, 3], None, ["C", "B", "A"])
    for y, m, u, colour in ((3, 496, 8, ANALYTE), (2, 487, 6, IODINE), (1, 484, 4, PRODUCT)):
        whisker(c, f(m - u, y), f(m + u, y), colour, 2.8, 0.17)
        c.text(f(m, y), STRUT + rf"{m} $\pm$ {u}", pos="above", gap=6)
