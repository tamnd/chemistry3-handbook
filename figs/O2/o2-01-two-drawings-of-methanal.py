"""O2, Chapter 1, fig:mov-two-drawings. The two drawings of one molecule of methanal."""

from _o2 import page, state
from _o2_01 import say

from chb.figlib import FULL, figure, molecules

H = 1.5
M = molecules.mechanism("mechanisms/methanal-two-drawings.yaml")


@figure("o2-01-two-drawings-of-methanal", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two drawings of methanal with an arrow with two heads between them. In the first one C and O share two pairs, and a curved arrow takes one of them to oxygen. "
            "In the second one C has a plus and three bonds, and O has three lone pairs and a minus.")
def two(c):
    page(c, FULL, H)
    state(c, M, 1, 1.6, 2.2, bond=1.05, letters=(2,))
    molecules.reaction_arrow(c, (5.6, 2.2), "<->", 1.5)
    state(c, M, 2, 8.6, 2.2, bond=1.05, letters=(2,))
    say(c, 2.75, 0.45, "eight electrons at each atom", "mutedtext")
    say(c, 9.75, 0.45, "six electrons at carbon", "mutedtext")
