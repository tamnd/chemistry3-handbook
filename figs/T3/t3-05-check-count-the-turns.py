"""T3, Chapter 5, fig:cbr-check-count. Two amounts for one filling of the vessel."""

from _t3 import MASS, ROUND, STRUT, page, says
from _t3_05 import bar, beside

from chb.figlib import figure


@figure("t3-05-check-count-the-turns", size=(5.3, 1.5), kind="graph", aspect="auto",
     alt="Two bars with their amounts. Metal, 0.020 mol, a line too thin to see. Product, 40 mol, a long bar.")
def count(c):
    page(c, 5.3, 1.5)
    for y, t, n, v in ((2.6, "metal", "0.020 mol", 0.02), (1.5, "product", "40 mol", 40)):
        bar(c, 2.4, y - 0.3, max(v * 8.2 / 40, 0.03), 0.6, ROUND if v < 1 else MASS)
        c.text((2.2, y), STRUT + t, pos="left", gap=0)
        beside(c, (2.4 + v * 8.2 / 40, y), n, "right", 0.2)
    says(c, 13.2, 0.55, "invented")
