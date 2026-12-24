"""A2, Chapter 10, fig:crs-in-reach. 4-Methylpentan-2-one with numbers at its carbon atoms, for a problem."""

from _a2_10 import CARBON, FULL, drawn, figure, page, tag


@figure("a2-10-problem-reach", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="The skeleton of 4-methylpentan-2-one with the numbers 1 to 6 at its carbon atoms: 1 is the CH3 beside the C=O, 2 the C=O, 3 the CH2, 4 the CH, "
            "and 5 and 6 are the two CH3 on it.")
def reach(c):
    page(c, FULL, 1.9)
    d = drawn(c, "4-methylpentan-2-one", 6.73, 2.4, 1.85, letters="all")
    for atom, n, angle in ((6, 1, 90), (5, 2, 90), (4, 3, 90), (2, 4, 90), (1, 5, 90), (3, 6, 180)):
        tag(c, d, atom, str(n), angle, 0.6, CARBON)
