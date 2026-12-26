"""B2, Chapter 9: pairs of partners."""

from _b2_09 import GREY, amino, page, words
from chb.figlib import FULL, figure, molecules


@figure("b2-09-pairs-of-partners", size=(FULL, 3.15), aspect="auto", kind="structure",
        alt="Three pairs of molecules. Alanine and pyruvate, glutamate and 2-oxoglutarate, aspartate and oxaloacetate. In each pair "
            "the left molecule has an NH3 group at the carbon atom beside the acid group, and the right one has a double-bonded O "
            "there. All else is the same.")
def pairs_of_partners(c):
    page(c, FULL, 3.15)
    words(c, 2.6, 7.7, "amino acid", GREY)
    words(c, 9.4, 7.7, "its twin, an oxo acid", GREY)
    for k, (a, b) in enumerate((("alanine", "pyruvate"), ("glutamate", "2-oxoglutarate"), ("aspartate", "oxaloacetate"))):
        y = 5.8 - 2.45 * k
        amino(c, (1.0, y), a, bond=0.62)
        amino(c, (7.7, y), a, top="O", bond=0.62)
        words(c, 3.2, y + 0.95, a, pos="right")
        words(c, 10.0, y + 0.95, b, pos="right")
        molecules.reaction_arrow(c, (6.0, y + 0.35), "<=>", 0.75)
