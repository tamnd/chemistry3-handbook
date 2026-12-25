"""M1, Chapter 11, fig:tac-check-patterns. Check question: three chains A, B and C with wedges. A is isotactic, drawn with all bonds away from the reader. B has no pattern, C is syndiotactic."""

from _m1_11 import flat, page, words
from chb.figlib import FULL, figure


@figure("m1-11-check-name-the-pattern", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Three zigzag chains with the letters A, B and C. A has only dashed bonds, B has wedges and dashes without order, C has them in turn.")
def check_name_the_pattern(c):
    page(c, FULL, 2.6)
    for y, name, word in ((5.0, "A", "ddddddddd"), (2.9, "B", "uuduuddud"), (0.8, "C", "dudududud")):
        words(c, 0.5, y + 0.45, name)
        flat(c, 1.9, y, word, bond=0.72)
