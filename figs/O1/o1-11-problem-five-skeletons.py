"""O1, Chapter 11, fig:cjg-problem-five. Five skeletons with two double bonds each, for a problem."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 1.6


@figure("o1-11-problem-five-skeletons", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletons. A: cyclohexa-1,4-diene. B: 2-methylbuta-1,3-diene. C: penta-1,2-diene. D: cyclohexa-1,3-diene. E: limonene, a ring of six with one "
            "double bond in it and a branch with another one on the far side.")
def five(c):
    page(c, FULL, H)
    for x, name, letter in ((1.3, "cyclohexa-1-4-diene", "A"), (4.0, "2-methylbuta-1-3-diene", "B"), (6.9, "penta-1-2-diene", "C"),
                            (9.4, "cyclohexa-1-3-diene", "D"), (12.0, "limonene", "E")):
        words(c, x - 1.05, 3.4, letter, "accent")
        centred(c, name, x, 1.9, bond=0.62)
