"""B1, Chapter 4, fig:pep-four. The chain His-Glu-Lys-Ala at pH 7.4 on paper, with both ends."""

from _b1 import STRUT, page
from _b1_03 import WORDS
from _b1_04 import paper
from chb.figlib import FULL, figure

CHAIN = ["His", "Glu", "Lys", "Ala"]


@figure("b1-04-field-chain-of-four", size=(FULL, 3.0), kind="structure",
        alt="A chain of four residues on a zigzag line that runs from the left to the right. At the left end is NH3+, at the right end COO-. The side chains "
            "stand up and down in turn: the ring of histidine up, the arm of glutamate with COO- down, the long arm of lysine with NH3+ up, and the CH3 "
            "of alanine down. Between two residues is a C=O and an N-H.")
def draw(c):
    page(c, FULL, 3.0)
    p = paper(c, CHAIN, 1.75, 3.05, b=1.0, up=False, side=0.62)
    for i, n in enumerate(CHAIN, 1):
        x, y = p[i, "A"]
        c.text((x, 0.35 if i % 2 else 7.2), STRUT + f"{WORDS[n]}", color="mutedtext")
    c.text((0.95, 2.35), STRUT + "amino end", color="ink")
    c.text((12.45, 3.85), STRUT + "acid end", color="ink")
