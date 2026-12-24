"""O2, Chapter 6, fig:alp-two-drawings. The enolate of acetone, one ion with two drawings."""

from _o2 import CENTRE, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.75
M = molecules.mechanism("mechanisms/propenolate-two-drawings.yaml")


@figure("o2-06-two-drawings-of-an-enolate", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two drawings of the enolate ion of acetone in brackets, with the sign with two heads between them. Left, a lone pair and the minus are on the CH2 carbon and there is C=O; one curved arrow goes from the pair to the C-C bond and one from C=O to oxygen. "
            "Right, there is C=C, and the minus is on oxygen.")
def drawings(c):
    page(c, FULL, H)
    y = 2.0
    _, a = frame(c, M, 1, 2.9, y, pin=2, bond=1.0)
    molecules.reaction_arrow(c, (a + 0.75, y + 0.25), "<->", 1.2)
    _, b = frame(c, M, 2, a + 2.8, y, pin=2, bond=1.0)
    for x, s in ((2.55, 1), (b + 0.35, -1)):
        c.path([(x + 0.18 * s, 4.0), (x, 4.0), (x, 0.95), (x + 0.18 * s, 0.95)], color="ink", width=0.9)
    say(c, 2.9 + (a - 2.9) / 2, 0.45, "minus on carbon: counts less", "mutedtext")
    say(c, a + 2.8 + (b - a - 2.8) / 2, 0.45, "minus on oxygen: counts more", CENTRE)
