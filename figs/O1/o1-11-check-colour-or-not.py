"""O1, Chapter 11, fig:cjg-check-colour. Four skeletons for the check question of Section 11.5."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 2.7


@figure("o1-11-check-colour-or-not", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four skeletons. A: buta-1,3-diene, two double bonds. B: retinol, five double bonds in a row. C: lycopene, thirteen double bonds, eleven of them "
            "in a row. D: squalene, six double bonds that are all apart.")
def colour(c):
    page(c, FULL, H)
    for x, y, name, letter, bond, lx in ((2.3, 5.75, "buta-1-3-diene", "A", 0.7, 0.4), (9.0, 5.75, "retinol", "B", 0.6, 4.4),
                                         (7.1, 3.45, "lycopene", "C", 0.46, 0.4), (7.0, 1.1, "squalene", "D", 0.46, 0.4)):
        words(c, lx, y, letter, "accent")
        centred(c, name, x, y, bond=bond)
