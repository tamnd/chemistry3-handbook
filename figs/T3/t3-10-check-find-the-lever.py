"""T3, Chapter 10, fig:lca-check-lever. Four inputs of an invented product, with their size and how well each is known."""

from _t3 import MASS, page, says, words
from _t3_10 import LEVER, bar

from chb.figlib import figure


@figure("t3-10-check-find-the-lever", size=(5.3, 2.8), kind="graph", aspect="auto",
        alt="Four bars in kilograms of carbon dioxide equivalent. P 6.0, known to 5 percent. Q 2.0, known to 60 percent. R 1.5, known to 10 percent. S 0.5, known to 50 percent.")
def fig(c):
    page(c, 5.3, 2.8)
    words(c, 1.3, 6.4, "kg CO$_2$e", pos="right")
    words(c, 12.9, 6.4, "known to", pos="left")
    for i, (n, v, u) in enumerate(LEVER):
        y = 5.1 - 1.15 * i
        words(c, 0.9, y + 0.4, n)
        bar(c, 1.3, y, v * 1.4, 0.8, MASS)
        words(c, 1.3 + v * 1.4 + 0.15, y + 0.4, f"{v:.1f}", pos="right")
        words(c, 12.9, y + 0.4, f"{u}\\%", pos="left")
    c.segment((1.3, 1.4), (1.3, 6.1), width=0.8)
    says(c, 13.2, 0.5, "invented numbers")
