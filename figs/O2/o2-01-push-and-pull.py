"""O2, Chapter 1, fig:mov-push-pull. What seven neighbours do to the carbon atom of C=O."""

from _o2 import OUT, page
from _o2_01 import acyl, say

from chb.figlib import FULL, figure

H = 2.05
PUSH, PULL = "#1D4ED8", OUT
SEVEN = (("R", "C", 1), ("SR", "S", 1.4), ("OR", "O", 2.2), ("NH_2", "N", 3.3), ("O^-", "O", 4.4), ("COR", "O", -2.6), ("Cl", "Cl", -3.6))


@figure("o2-01-push-and-pull", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Seven groups C=O with different neighbours. On the left, under the word push, a blue arrow points from the neighbour to carbon, thin for a carbon group R, a little thicker for SR, thicker for OR, thick for NH2 and thickest for O with a minus. "
            "On the right, under the word pull, a brown arrow points from carbon to a second C=O group and to Cl.")
def sort(c):
    page(c, FULL, H)
    for k, (words, element, much) in enumerate(SEVEN):
        x = (0.85 + 1.8 * k) if k < 5 else (10.4, 12.45)[k - 5]
        C, O, a, b = acyl(c, x, 2.65, right=(words, element), left="R", bond=0.56)
        ink = PUSH if much > 0 else PULL
        p, q = (x + 0.95, 1.5), (x + 0.1, 1.5)
        c.arrow(*((p, q) if much > 0 else (q, p)), color=ink, width=abs(much))
    c.segment((9.35, 0.4), (9.35, 5.0), color="light", width=0.8)
    say(c, 4.6, 4.7, "push: C=O gets more patient", PUSH)
    say(c, 11.4, 4.7, "pull: it gets readier", PULL)
    say(c, 4.6, 0.55, "the wider the arrow, the stronger", "mutedtext")
