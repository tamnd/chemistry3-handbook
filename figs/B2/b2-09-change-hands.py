"""B2, Chapter 9: change hands."""

from _b2_09 import INK, amino, hand, helper, page, words
from chb.figlib import FULL, figure, molecules


@figure("b2-09-change-hands", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="Two rows. In the first row alanine and the helper with an O in its hand become pyruvate and the helper with an amino "
            "group in its hand. In the second row 2-oxoglutarate and the helper with the amino group become glutamate and the "
            "helper with an O in its hand.")
def change_hands(c):
    page(c, FULL, 3.0)
    for y, a, b, one, two, full in ((5.35, "alanine", "alanine", "alanine", "pyruvate", False), (1.55, "glutamate", "glutamate", "2-oxoglutarate", "glutamate", True)):
        amino(c, (0.95, y), a, top="O" if full else "N", bond=0.6)
        amino(c, (8.0, y), b, top="N" if full else "O", bond=0.6)
        words(c, 1.9, y - 1.15, one)
        words(c, 9.0, y - 1.15, two)
        words(c, 4.0, y + 0.15, "+")
        hand(c, 5.05, y, full, 1.4)
        molecules.reaction_arrow(c, (6.1, y + 0.15), "<=>", 0.8)
        words(c, 11.35, y + 0.15, "+")
        hand(c, 12.4, y, not full, 1.4)
    words(c, 0.2, 7.3, "first half: the group goes to the helper", INK, "right")
    words(c, 0.2, 3.5, "second half: the helper gives it to the next one", INK, "right")
