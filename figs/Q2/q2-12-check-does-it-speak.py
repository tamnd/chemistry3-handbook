"""Q2, Chapter 12, fig:err-speaks-check. Four lists and four questions."""
from _q2_12 import FULL, STRUT, figure, page, table


@figure("q2-12-check-does-it-speak", size=(FULL, 2.1), kind="drawing",
        alt="A table with four rows: ten short alkanes and a longer alkane; 60 neutral molecules and an ion; pairs of molecules that lean on each other and the top of a reaction path; twelve amines and a new amine.")
def chart(c):
    page(c, FULL, 2.1)
    body = [["", "the list", "the question"], ["1", "ten alkanes, methane to decane", "an alkane with 20 carbon atoms"], ["2", "60 neutral molecules", "an ion of ammonia, $\\mathrm{NH_4^+}$"],
            ["3", "pairs of molecules that lean on each other", "the energy of the pass of a reaction"], ["4", "twelve amines", "a thirteenth amine of the same size"]]
    table(c, 0.1, 5.2, (0.9, 6.2, 6.1), body, h=0.98, left=(0, 1, 2), lines_at=(2, 3, 4))
