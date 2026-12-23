"""O1, Chapter 11, fig:cjg-error-longer. Two oily molecules with many double bonds: only the row counts."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 2.5


@figure("o1-11-longer-molecule-stronger-colour", size=(FULL, H), aspect="auto", kind="structure",
        alt="Squalene, thirty carbon atoms with six double bonds that stand apart, a colourless oil. Retinal, twenty carbon atoms with six double bonds in one row.")
def longer(c):
    page(c, FULL, H)
    centred(c, "squalene", 6.73, 5.05, bond=0.55)
    words(c, 6.73, 3.75, "squalene: 30 carbon atoms, 6 double bonds, all apart")
    centred(c, "retinal", 6.73, 2.0, bond=0.55)
    words(c, 6.73, 0.45, "retinal: 20 carbon atoms, 6 double bonds in one row")
