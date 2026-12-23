"""O1, Chapter 11, fig:cjg-three-colours. Three molecules with eleven or more double bonds in a row, and where they are found."""

from _o1_11 import centred, page, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o1-11-three-natural-colours", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three long skeletons under one another. Lycopene, an open chain, from tomatoes. Beta-carotene with a ring at each end, from carrots. "
            "Canthaxanthin, the same with a C=O group in each ring, from the food of flamingos.")
def three(c):
    page(c, FULL, H)
    for y, name, text, where in ((7.0, "lycopene", "lycopene", "in tomatoes"), (4.45, "beta-carotene", "β-carotene", "in carrots"),
                                 (1.9, "canthaxanthin", "canthaxanthin", "in the food of flamingos")):
        centred(c, name, 6.73, y, bond=0.5)
        words(c, 6.73, y - 1.15, f"{text}, {where}")
