"""B3, Chapter 3, fig:pkg-tyrosine. The two swaps of a topoisomerase of type I of bacteria: the oxygen of a tyrosine takes the 5' phosphate from the 3' oxygen of the next sugar, and gives it back."""

from _b3 import DNA, PROTEIN, page
from _b3_01 import panel, words
from _b3_07 import attack
from chb.figlib import FULL, figure


@figure("b3-03-oh-of-tyrosine", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Two panels with a phosphorus in the middle. In the cut, an arrow goes from the oxygen of tyrosine to the phosphorus, and one from the bond to the oxygen of the sugar at the left. In the closing the arrows go the other way: the oxygen of the sugar attacks, and the oxygen of tyrosine leaves.")
def tyrosine(c):
    page(c, FULL, 2.75)
    for x0, state, title in ((0.05, "left>right", "the cut"), (6.85, "right>left", "the closing")):
        panel(c, x0 + 0.05, 0.75, x0 + 6.6, 6.85)
        words(c, x0 + 3.3, 1.2, title, colour="mutedtext")
        attack(c, x0, (("3\u2032 end of", "the strand"), DNA), (("tyrosine", "of enzyme"), PROTEIN), ("next sugar", DNA), state)
