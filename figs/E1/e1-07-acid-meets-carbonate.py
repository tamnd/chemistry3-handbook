"""E1, Chapter 7, fig:bak-acid-meets-carbonate. One hydrogen ion and one hydrogencarbonate ion give water and carbon dioxide."""

from _e1_07 import ACID, BASE, SHAPES, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

H = 1.45
ch.conserved({"H+": 1, "HCO3-": 1}, {"H2O": 1, "CO2": 1})


@figure("e1-07-acid-meets-carbonate", size=(FULL, H), kind="particles",
        alt="From left to right: a hydrogen ion from the acid, plus a hydrogencarbonate ion from the baking soda, an arrow, a water molecule, plus a carbon dioxide "
            "molecule. The atoms are the same on both sides.")
def acid_meets(c):
    page(c, FULL, H, 0.25)
    y = 2.7
    ch.molecule(c, (1.1, y), "H+", r=0.62, show="symbol")
    ch.molecule(c, (4.3, y), "HCO3-", r=0.52, shapes=SHAPES)
    ch.molecule(c, (8.95, y), "H2O", r=0.58)
    ch.molecule(c, (12.05, y), "CO2", r=0.5)
    for x in (2.4, 10.42):
        c.label((x, y), "+", pos="center", size="Large")
    c.arrow((6.3, y), (7.7, y), width=1.8)
    for x, s, words, colour in ((1.1, "H+", "from the acid", ACID), (4.3, "HCO3-", "from the baking soda", BASE), (8.95, "H2O", "stays in the dough", "mutedtext"),
                                (12.05, "CO2", "the gas", "mutedtext")):
        c.label((x, 1.05), ch.tex(s), pos="center")
        c.text((x, 0.45), words, color=colour)
