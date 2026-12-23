"""O1, Chapter 11, fig:cjg-problem-locked. Three dienes whose middle bond is held by a ring, for a problem."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 1.6


@figure("o1-11-problem-locked-dienes", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletons. A: cyclopenta-1,3-diene, a ring of five with both double bonds in it. B: cyclohexa-1,3-diene, a ring of six with both in it. C: "
            "3-methylidenecyclohex-1-ene, a ring of six with one double bond in the ring and one that points out of it.")
def locked(c):
    page(c, FULL, H)
    for x, name, letter in ((2.8, "cyclopenta-1-3-diene", "A"), (7.0, "cyclohexa-1-3-diene", "B"), (11.4, "3-methylidenecyclohex-1-ene", "C")):
        words(c, x - 1.6, 2.0, letter, "accent")
        centred(c, name, x, 2.0)
