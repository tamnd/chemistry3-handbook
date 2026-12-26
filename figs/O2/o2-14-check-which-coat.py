"""O2, Chapter 14, fig:ser-check-coat. The plan of a learner for Ala-Ser, without a coat."""

from _o2_14 import OUT, chain, page, way, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-14-check-which-coat", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two molecules with a plus sign between them, and an arrow to the words Ala-Ser with a question mark. The first is alanine with a free NH2 group and the letter X at its C=O. "
            "The second is serine with a free NH2 group, an OH group on its side chain and an OH group at its acid end.")
def learner(c):
    page(c, FULL, H)
    chain(c, "A", 0.3, 2.35, 0.85, left="NH2", right="X", colours={21: OUT})
    words(c, 4.45, 2.35, "+")
    chain(c, "S", 5.0, 2.35, 0.85, left="NH2", right="OH")
    way(c, 10.0, 2.35, 1.1)
    words(c, 12.3, 2.35, "Ala-Ser?")
    words(c, 2.05, 0.35, "alanine with X")
    words(c, 6.9, 0.35, "serine")
