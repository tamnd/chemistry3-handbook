"""M1, Chapter 1, fig:btl-from-monomer-to-unit. A double bond that opens, and two molecules with two ends that join."""

from _m1_01 import PE, PET, TWO, bracketed, page, shape, words

from chb.figlib import FULL, figure
from chb.figlib.molecules import reaction_arrow


@figure("m1-01-from-monomer-to-unit", size=(FULL, 2.6), kind="structure",
        alt="Top: ethene with its double bond, an arrow with the words nothing leaves, and the unit of two CH2 groups between brackets. "
            "Bottom: terephthalic acid plus ethane-1,2-diol, an arrow with the words water leaves, and the unit of PET between brackets.")
def ways(c):
    page(c, FULL, 2.6)
    shape(c, "ethene", 4.0, 5.2, bond=0.85, letters="all")
    reaction_arrow(c, (5.9, 5.2), length=1.7, above="nothing leaves")
    bracketed(c, PE, 9.9, 5.2, bond=0.85, letters="all", pad=0.42)
    shape(c, "terephthalic-acid", 1.75, 1.9, bond=0.52)
    words(c, 3.5, 1.9, "+")
    shape(c, "ethane-1-2-diol", 4.95, 1.9, bond=0.52)
    reaction_arrow(c, (6.35, 1.9), length=1.6, above="water leaves")
    bracketed(c, PET, 10.75, 1.9, bond=0.52, turn="level", pad=0.3)
    words(c, 7.15, 1.4, "at each link", TWO)
