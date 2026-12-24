"""O2, Chapter 6, fig:alp-in-acid. Ethanal becomes its enol with an acid."""

from _o2 import page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.75
M = molecules.mechanism("mechanisms/ethanal-becomes-ethenol-in-acid.yaml")


@figure("o2-06-keto-enol-in-acid", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ethanal becomes its enol in two steps with an acid. First the lone pair of oxygen takes a proton from the ion H3O+, and there is a plus on oxygen. Then the lone pair of water takes a hydrogen atom from the alpha carbon, the pair of the C-H bond becomes C=C, and the pi pair goes to oxygen. H3O+ is back at the end. No drawing has a minus.")
def way(c):
    page(c, FULL, H)
    y, x = 1.9, 0.1
    for k, words in enumerate(("a proton comes to O", "water takes one from C", "the enol, and the acid again")):
        _, e = frame(c, M, k + 1, x, y, pin=5, bond=0.82)
        say(c, (x + e) / 2, 0.4, words, "mutedtext")
        if k < 2:
            molecules.reaction_arrow(c, (e + 0.12, y - 0.1), "<=>", 0.7)
        x = e + 0.98
