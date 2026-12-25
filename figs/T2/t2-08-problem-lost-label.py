"""T2, Chapter 8, fig:eqs-problem-lost-label. The curve with the six leftovers of the chain, without a word at them."""

from _t2_08 import CHAIN, dot, page, square, words

from chb.figlib import FULL, figure


@figure("t2-08-problem-lost-label", size=(FULL, 3.35), kind="graph",
        alt="The square with the curve for alpha 2.5 and six open rings on it, from 0.39 to 0.89 in the liquid. No ring has a label.")
def views(c):
    page(c, FULL, 3.35)
    g = square(c, 2.6, 1.4, 6.1)
    for x, y, _ in CHAIN:
        dot(c, g(x, y), ring=True)
    words(c, 9.3, 5.4, ["six bottles,", "one ring for each"], pos="right")
