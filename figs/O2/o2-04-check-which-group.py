"""O2, Chapter 4, fig:gri-check-group. A molecule with a ketone and an ester."""

from _o2 import page
from _o2_04 import sk

from chb.figlib import FULL, figure

H = 0.95


@figure("o2-04-check-which-group", size=(FULL, H), kind="drawing",
        alt="The skeleton of methyl 6-oxoheptanoate: a chain of seven carbon atoms with a C=O group on the second atom from the left end, and a COOCH3 group at the right end.")
def check(c):
    page(c, FULL, H)
    sk(c, "methyl-6-oxoheptanoate", 6.73, 1.2, 0.95)
