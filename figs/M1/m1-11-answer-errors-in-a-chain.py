"""M1, Chapter 11, fig:tac-answer-errors. Answer: the letters of the two chains X and Y. X has the letters r in pairs, Y has them one by one."""

from _m1_11 import flat, letters, page, words
from chb.figlib import FULL, figure


@figure("m1-11-answer-errors-in-a-chain", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="The two zigzag chains with rings round the two single dashed bonds of X, and the letters m and r under each chain.")
def answer_errors_in_a_chain(c):
    page(c, FULL, 2.5)
    for y, name, word, wrong in ((3.95, "X", "uuduuuuduu", (2, 7)), (0.95, "Y", "uuudddduuu", ())):
        words(c, 0.5, y + 0.55, name)
        tops = flat(c, 1.7, y, word, bond=0.7, wrong=wrong)
        letters(c, [p[0] for p in tops], y - 0.45, word)
