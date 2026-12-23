"""A2, Chapter 10, fig:crs-check-hmbc. Ethyl propanoate with numbers at its carbon atoms."""

from _a2_10 import CARBON, FULL, STRUT, drawn, figure, page, tag


@figure("a2-10-check-hmbc", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="The skeleton of ethyl propanoate with the numbers 1 to 5: 1 is the CH3 and 2 the CH2 of the acid side, 3 is the C=O, 4 is the CH2 at the "
            "oxygen atom and 5 is its CH3.")
def check(c):
    page(c, FULL, 1.95)
    d = drawn(c, "ethyl-propanoate", 6.73, 2.2, 1.75, letters="all")
    for atom, n, angle in ((7, 1, 90), (6, 2, 270), (4, 3, 270), (2, 4, 90), (1, 5, 270)):
        tag(c, d, atom, str(n), angle, 0.55, CARBON)
    c.text((6.73, 0.3), STRUT + "the numbers of the five carbon atoms", color="mutedtext")
