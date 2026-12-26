"""B3, Chapter 7, fig:rnp-first-step. The oxygen at carbon 2' of the branch A attacks the phosphorus at the first border; the oxygen at 3' of exon 1 leaves on the other side, in line with it."""

from _b3 import GREY, page
from _b3_01 import lines, panel, words
from _b3_07 import INKS, INTRON, attack
from chb.figlib import FULL, figure

EXON1, A, FIRST = (("last letter", "of exon 1"), INKS["exon 1"]), (("the A in", "the intron"), INTRON), ("first letter, intron", INTRON)


@figure("b3-07-first-step", size=(FULL, 3.5), aspect="auto", kind="mechanism",
        alt="Two panels. On the left the phosphorus atom at the first border holds the last letter of exon 1 and the first letter of the intron. An arrow goes from the oxygen at 2 prime of the A to phosphorus, and a second one from the bond to the oxygen of exon 1. On the right the A holds the phosphate and exon 1 has a free OH group.")
def first_step(c):
    page(c, FULL, 3.5)
    for k, (title, state) in enumerate((("the attack", "left>right"), ("afterwards", "right"))):
        x0 = 0.06 + 6.74 * k
        panel(c, x0, 0.15, x0 + 6.6, 8.7, GREY, 0.97)
        words(c, x0 + 3.3, 8.3, title)
        xp, y, xo = attack(c, x0, EXON1, A, FIRST, state)
        words(c, xo["left"] - 0.26, y - 0.32, "3\u2032", colour="mutedtext")
        words(c, xo["right"] + 0.26, y - 0.32, "2\u2032", colour="mutedtext")
        c.path([(xp + 1.25, 2.52), (xp + 2.0, 2.65), (xp + 2.35, 3.3), (xp + 2.35, y - 0.62)], color=INTRON, width=1.6, dash="dashed")
        c.segment((xp + 2.35, y + 0.62), (xp + 2.35, 7.0), color=INTRON, width=1.6, dash="dashed")
        words(c, xp + 2.35, 7.3, "to exon 2", colour="mutedtext")
        lines(c, x0 + 3.3, 1.35, (("the O at 2\u2032 comes from one side,", "the O at 3\u2032 leaves on the other") if k == 0 else ("exon 1 has a free 3\u2032-OH group,", "and the intron is a loop with a tail")))
