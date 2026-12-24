"""O2, Chapter 6, fig:alp-problem-two-sides. (R)-2-Methylcyclopentan-1-one and a base."""

from _o2 import page
from _o2_01 import middle, say
from _o2_06 import ENOL_INK, FIVE

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-06-problem-two-sides", size=(FULL, H), aspect="auto", kind="structure",
        alt="A ring of five carbon atoms with C=O at the top. The carbon atom at the left of C=O has a methyl group on a wedge and an H atom behind the page. The carbon atom at the right of C=O has two H atoms. Beside the molecule stands the letter B with a lone pair and a minus, a base.")
def two(c):
    page(c, FULL, H)
    d = middle(c, FIVE, 5.6, 2.2, 0.95)
    say(c, 5.6, 0.35, r"(\textit{R})-2-methylcyclopentan-1-one", "mutedtext")
    say(c, 9.7, 2.3, r"\textbf{B}", ENOL_INK)
    for s in (-0.1, 0.1):
        c.circle((9.38, 2.3 + s), 0.035, color=None, fill=ENOL_INK)
    say(c, 9.95, 2.55, r"\(-\)", ENOL_INK)
    say(c, 9.7, 0.35, "a base", "mutedtext")
    return d
