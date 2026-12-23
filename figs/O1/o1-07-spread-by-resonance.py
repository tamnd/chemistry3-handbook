"""O1, Chapter 7, fig:hil-spread-by-resonance. The allyl cation in two drawings and the benzyl cation in four."""

from _o1_07 import page

from chb.figlib import FULL, figure, molecules

ALLYL = molecules.mechanism("mechanisms/allyl-cation-two-drawings.yaml")
BENZYL = molecules.mechanism("mechanisms/benzyl-cation-four-drawings.yaml")


@figure("o1-07-spread-by-resonance", size=(FULL, 2.7), kind="mechanism",
        alt="Above: two drawings of the allyl cation with the plus at one end and at the other end, and a curved arrow from the double bond. Below: four drawings of the "
            "benzyl cation. The plus stands at the carbon atom beside the ring, and at three places of the ring.")
def spread(c):
    page(c, FULL, 2.7)
    molecules.steps(c, ALLYL, at=(3.6, 6.6), bond=0.95, letters="all")
    molecules.steps(c, BENZYL, at=(0.2, 4.4), bond=0.92, gap=0.3, letters=(7,))
