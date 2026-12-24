"""O2, Chapter 6, fig:alp-resonance-or-tautomer. Two drawings of one ion, and two substances."""

from _o2 import CENTRE, both, page
from _o2_01 import S3 as S
from _o2_01 import frame, say, shape
from _o2_06 import HOP, forms, panel

from chb.figlib import FULL, figure, molecules

H = 2.55
M = molecules.mechanism("mechanisms/propenolate-two-drawings.yaml")
KETO = shape("propanone", "[H]CC(C)=O", [(-1.35, 0.36), (-S, -0.5), (0, 0), (S, -0.5), (0, 1)])
ENOL = shape("prop-1-en-2-ol", "C=C(C)O[H]", [(-S, -0.5), (0, 0), (S, -0.5), (0, 1), (0.86, 1.45)])


@figure("o2-06-resonance-or-tautomer", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows. Above, the two drawings of the enolate of acetone with one arrow that has two heads, and the words: no atom has moved, one particle. "
            "Below, acetone and its enol with two arrows, one each way. One H atom is marked: it stands on carbon at the left and on oxygen at the right. The words: an atom has moved, two substances.")
def two(c):
    page(c, FULL, H)
    panel(c, 0.05, 3.35, 13.4, 6.4)
    panel(c, 0.05, 0.05, 13.4, 3.2)
    y = 4.65
    frame(c, M, 1, 0.6, y, pin=2, bond=0.85, arrows=False)
    molecules.reaction_arrow(c, (3.35, y + 0.15), "<->", 1.1)
    frame(c, M, 2, 5.3, y, pin=2, bond=0.85, arrows=False)
    say(c, 8.0, y + 0.45, r"\textbf{no atom has moved}", CENTRE, "right")
    say(c, 8.0, y - 0.15, "one particle, two drawings", pos="right")
    y = 1.6
    forms(c, KETO, 1.75, y, 0.85, 1)
    both(c, (3.35, y), 1.1)
    forms(c, ENOL, 6.1, y, 0.85, 5)
    say(c, 8.0, y + 0.3, r"\textbf{an H atom has moved}", HOP, "right")
    say(c, 8.0, y - 0.3, "two substances in balance", pos="right")
