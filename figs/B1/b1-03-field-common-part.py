"""B1, Chapter 3, fig:ami-common. Glycine, alanine, serine and lysine: the same part four times, and four side chains in colour."""

from _b1 import STRUT, page
from _b1_03 import WORDS, amino

from chb.figlib import FULL, figure


@figure("b1-03-field-common-part", size=(FULL, 1.95), kind="structure",
        alt="Structural formulas of glycine, alanine, serine and lysine at pH 7 in a row. In all four a carbon atom has NH3+ at the left, "
            "COO- at the right and H below, in dark ink. Above it is the side chain in colour: H in glycine, CH3 in alanine, CH2OH in "
            "serine, and a chain of four carbon atoms with NH3+ at its end in lysine.")
def draw(c):
    page(c, FULL, 1.95)
    for x, name in ((1.6, "Gly"), (4.85, "Ala"), (8.1, "Ser"), (11.3, "Lys")):
        amino(c, name, x, 1.55, b=0.58)
        c.text((x, 0.3), STRUT + WORDS[name], color="mutedtext")
