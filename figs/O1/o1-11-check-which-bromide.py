"""O1, Chapter 11, fig:cjg-check-bromide. Three bromides for the check question of Section 11.1."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 1.1


@figure("o1-11-check-which-bromide", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletons. A: 1-bromobutane, a chain of four with bromine at the end. B: 2-bromo-2-methylpropane, a carbon atom with "
            "three branches and bromine. C: bromoethane.")
def bromides(c):
    page(c, FULL, H)
    for x, name, letter in ((2.6, "1-bromobutane", "A"), (7.0, "2-bromo-2-methylpropane", "B"), (11.0, "bromoethane", "C")):
        words(c, x - 1.9 if letter == "A" else x - 1.6, 1.4, letter, "accent")
        centred(c, name, x, 1.4)
