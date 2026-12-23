"""O1, Chapter 12, fig:rad-between. Linoleic acid and what its kinds of C-H bonds cost."""

from _o1_12 import IN, KJ, OUT, WRONG, bubble, mark, page, put, skeletal, words

from chb.figlib import FULL, figure

H = 2.6
BETWEEN = 320      # kJ/mol, 76.4 kcal/mol, lamberson2014


@figure("o1-12-between-two-double-bonds", size=(FULL, H), aspect="auto", kind="structure",
        alt="The chain of linoleic acid with its two double bonds. A red spot is on the carbon between the two double bonds, where a C-H bond costs "
            "320. Brown spots are on the two carbons beside one double bond, where it costs 372. A blue spot is on a carbon far from the double "
            "bonds, where it costs 413 kilojoules per mole.")
def between(c):
    page(c, FULL, H)
    d = put(c, lambda cc, p: skeletal(cc, "linoleic-acid", p, bond=0.72), 0.35, 3.3)
    for n, colour in ((8, WRONG), (5, OUT), (11, OUT), (14, IN)):
        mark(c, d.at[n - 1], colour, r=0.24, k=0.55)
    for y, kj, t, colour in ((5.35, KJ["secondary-H"], "in the middle of the chain", IN), (3.3, KJ["allylic-H"], "beside one double bond", OUT),
                             (1.25, BETWEEN, "between two double bonds", WRONG)):
        bubble(c, 8.55, y - 0.75, 13.2, y + 0.75, [f"C-H costs {kj}", t], colour)
