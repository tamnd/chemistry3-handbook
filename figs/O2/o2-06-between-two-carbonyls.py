"""O2, Chapter 6, fig:alp-between. Three drawings of the enolate of pentane-2,4-dione."""

from _o2 import CENTRE, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.6
M = molecules.mechanism("mechanisms/dione-enolate-three-drawings.yaml")


@figure("o2-06-between-two-carbonyls", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings of one ion with the sign with two heads between them. In the first the minus is on the left oxygen atom, in the second on the carbon atom in the middle, in the third on the right oxygen atom. Curved arrows show how the pairs move.")
def three(c):
    page(c, FULL, H)
    y, x = 1.95, 1.0
    for k, words in enumerate(("minus on O", "minus on C", "minus on O")):
        _, e = frame(c, M, k + 1, x, y, pin=2, bond=0.88)
        say(c, (x + e) / 2, 0.45, words, CENTRE if k != 1 else "mutedtext")
        if k < 2:
            molecules.reaction_arrow(c, (e + 0.12, y + 0.1), "<->", 0.75)
        x = e + 1.0
