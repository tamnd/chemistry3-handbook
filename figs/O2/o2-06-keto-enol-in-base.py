"""O2, Chapter 6, fig:alp-in-base. Ethanal becomes its enol with a base."""

from _o2 import page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.9
M = molecules.mechanism("mechanisms/ethanal-becomes-ethenol-in-base.yaml")


@figure("o2-06-keto-enol-in-base", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ethanal becomes its enol in two steps with a base. First hydroxide takes a proton from the alpha carbon, the pair moves in to C=C, and the pi pair goes to oxygen: the enolate with a minus. Then the oxygen atom takes a proton from water. OH- is back at the end. No drawing has a plus.")
def way(c):
    page(c, FULL, H)
    y, x = 2.25, 0.2
    for k, words in enumerate((("the base takes", "one from C"), ("water gives", "one to O"), ("the enol, and", "the base again"))):
        _, e = frame(c, M, k + 1, x, y, pin=5, bond=0.86)
        for n, line in enumerate(words):
            say(c, (x + e) / 2, 0.75 - 0.42 * n, line, "mutedtext")
        if k < 2:
            molecules.reaction_arrow(c, (e + 0.25, y - 0.1), "<=>", 0.8)
        x = e + 1.3
