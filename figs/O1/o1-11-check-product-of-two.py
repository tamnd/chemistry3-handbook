"""O1, Chapter 11, fig:cjg-check-two. Four products of an alkyne for the check question of Section 11.2."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 1.35


@figure("o1-11-check-product-of-two", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four skeletons. A: 2-bromopropene. B: 2,2-dibromopropane. C: propene. D: (E)-1,2-dibromopropene.")
def two(c):
    page(c, FULL, H)
    for x, name, letter in ((1.9, "2-bromopropene", "A"), (5.2, "2-2-dibromopropane", "B"), (8.4, "propene", "C"),
                            (11.7, "1e-1-2-dibromopropene", "D")):
        words(c, x - 1.35, 1.7, letter, "accent")
        centred(c, name, x, 1.7)
