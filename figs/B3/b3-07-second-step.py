"""B3, Chapter 7, fig:rnp-second-step. The free 3'-OH group of exon 1 attacks the phosphorus at the second border; the oxygen at 3' of the last letter of the intron leaves."""

from _b3 import GREY, page
from _b3_01 import lines, panel, words
from _b3_07 import INKS, INTRON, attack
from chb.figlib import FULL, figure

EXON1, LAST, EXON2 = (("last letter", "of exon 1"), INKS["exon 1"]), (("last letter,", "intron"), INTRON), ("first letter, exon 2", INKS["exon 2"])


@figure("b3-07-second-step", size=(FULL, 3.3), aspect="auto", kind="mechanism",
        alt="Two panels. On the left the phosphorus atom at the second border holds the last letter of the intron and the first letter of exon 2. An arrow goes from the oxygen at 3 prime of exon 1 to phosphorus, and a second one from the bond to the oxygen of the intron. On the right the phosphate joins exon 1 and exon 2, and the intron has a free OH group.")
def second_step(c):
    page(c, FULL, 3.3)
    for k, (title, state) in enumerate((("the attack", "right>left"), ("afterwards", "left"))):
        x0 = 0.06 + 6.74 * k
        panel(c, x0, 0.15, x0 + 6.6, 8.2, GREY, 0.97)
        words(c, x0 + 3.3, 7.8, title)
        xp, y, xo = attack(c, x0, EXON1, LAST, EXON2, state)
        words(c, xo["left"] - 0.26, y - 0.32, "3\u2032", colour="mutedtext")
        words(c, xo["right"] + 0.26, y - 0.32, "3\u2032", colour="mutedtext")
        c.segment((xp + 2.35, y + 0.62), (xp + 2.35, 6.75), color=INTRON, width=1.6, dash="dashed")
        words(c, xp + 2.3, 7.05, "to the branch", colour="mutedtext")
        lines(c, x0 + 3.3, 1.35, (("the free end of exon 1 comes,", "the end of the intron leaves") if k == 0 else ("a bond from 3\u2032 to 5\u2032 as all others:", "the seam cannot be seen")))
