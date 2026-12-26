"""M1, Chapter 11, fig:tac-signatures. The mark of one error. When the site decides, the next unit is right again: two letters r side by side. When the end decides, the chain goes on on the new side: one letter r."""

from _m1_11 import WRONG, comb, letters, lines, page, unit
from chb.figlib import FULL, figure


@figure("m1-11-one-error-two-signatures", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two chains of eleven units. In the upper one a single group stands below the line, with two letters r beside it. In the lower one all groups after the sixth stand below, with one letter r.")
def one_error_two_signatures(c):
    page(c, FULL, 2.6)
    for y, word, rows_ in ((4.9, "uuuuuduuuuu", ("the site decides:", "one unit is wrong,", "the next one is right")), (1.75, "uuuuuuddddd", ("the end decides:", "it follows the unit", "before it"))):
        xs = comb(c, 4.6, y, word, step=0.82, high=0.5, r=0.14)
        letters(c, xs, y - 1.05, word)
        lines(c, 0.2, y + 0.4, rows_, pos="right")
        k = word.index("d")
        c.arrow((xs[k], y + 1.25), (xs[k], y + 0.3), color=WRONG, width=1.2)
