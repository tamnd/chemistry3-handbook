"""M1, Chapter 11, fig:tac-problem-errors. Problem: two chains with errors, X and Y."""

from _m1_11 import flat, page, words
from chb.figlib import FULL, figure


@figure("m1-11-problem-errors-in-a-chain", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Two zigzag chains. X has wedges with two single dashed bonds. Y begins with wedges, goes on with five dashed bonds and ends with wedges.")
def problem_errors_in_a_chain(c):
    page(c, FULL, 2.1)
    for y, name, word in ((3.25, "X", "uuduuuuduu"), (0.75, "Y", "uuudddduuu")):
        words(c, 0.5, y + 0.55, name)
        flat(c, 1.7, y, word, bond=0.7)
