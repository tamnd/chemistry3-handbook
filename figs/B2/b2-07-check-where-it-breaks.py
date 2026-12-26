"""B2, Chapter 7, fig:cit-check-break. Four ions for the check."""

from _b2_07 import FULL, figure, mol, page, say

H = 2.6


@figure("b2-07-check-where-it-breaks", size=(FULL, H), kind="structure",
        alt="Four ions of five carbon atoms, each with a carboxylate at its right end. One: a plain chain. Two: a C=O two atoms away from the carbon atom of the carboxylate. Three: a C=O right beside the carboxylate. Four: an OH in the place of the C=O of ion two.")
def draw(c):
    page(c, FULL, H)
    for k, name in enumerate(("pentanoate", "3-oxopentanoate", "2-oxopentanoate", "3-hydroxypentanoate")):
        x, y = 3.6 + 6.6 * (k % 2), 5.1 - 3.3 * (k // 2)
        mol(c, name, x, y, bond=0.85)
        say(c, x - 2.9, y, f"{k + 1}")
