"""A2, Chapter 7, fig:shi-check-place. 3-Methylbutyl ethanoate with a letter at each kind of hydrogen."""

from _a2_07 import FULL, PROTON, draw, figure, letters_at, page

NAME = "3-methylbutyl-ethanoate"


@figure("a2-07-check-place", size=(FULL, 1.5), aspect="auto", kind="structure",
        alt="The formula of 3-methylbutyl ethanoate with letters: a at the CH3 beside the carbonyl group, b at the CH2 on oxygen, c at the "
            "next CH2, d at the CH, and e at the two CH3 groups at the end.")
def place(c):
    page(c, FULL, 1.5)
    d = draw(c, NAME, 6.73, 1.9, 1.15)
    letters_at(c, d, NAME, [(n, word, PROTON) for n, word in ((1, "a"), (5, "b"), (6, "c"), (7, "d"), (8, "e"), (9, "e"))])
