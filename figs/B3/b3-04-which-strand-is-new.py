"""B3, Chapter 4, fig:rpl-which-strand. A wrong pair G with T; the old strand has a mark on the A of GATC, the new one has none yet, and the repair cuts the new one."""

from _b3 import WRONG, page, tint
from _b3_01 import scissors, words
from _b3_04 import HOLD
from _b3_strand import APART, FILL, duplex, partner
from chb.figlib import FULL, figure

OLD = "CGATCTTGCAAGATCA"
SITE = 7


@figure("b3-04-which-strand-is-new", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="A helix with sixteen pairs as letter blocks. The upper strand has a small flag at the A of each word GATC. The lower one has no flags. In the middle G stands opposite T in a red field. Scissors point at the lower strand, and a bracket shows the piece of it that goes out.")
def which_strand(c):
    page(c, FULL, 2.3)
    new = list(partner(OLD))
    if OLD[SITE] != "G" or OLD.count("GATC") != 2:
        raise ValueError("the wrong pair or the words GATC are not where they should be")
    new[SITE] = "T"
    y = 2.2
    xs = duplex(c, 1.25, y, OLD, "".join(new))
    for k in range(len(OLD) - 3):
        if OLD[k:k + 4] == "GATC":
            x = xs[k + 1]
            c.segment((x, y + APART + 0.1), (x, y + APART + 0.55), color=FILL["A"], width=1.3)
            c.circle((x, y + APART + 0.66), 0.17, fill="#FCD34D", color="#92400E", width=0.9)
            words(c, x + 0.27, y + APART + 0.7, "a mark", "right", "#92400E")
    words(c, xs[7] + 0.35, y + APART + 0.7, "old strand", "right")
    words(c, 13.3, 0.9, "new strand, no marks yet", "left")
    scissors(c, (xs[2] + xs[3]) / 2, y - 0.15, 0.5, 90, WRONG)
    c.path([(xs[3], y - 0.32), (xs[3], y - 0.55), (xs[9], y - 0.55), (xs[9], y - 0.32)], color=HOLD, width=1.3)
    words(c, (xs[3] + xs[9]) / 2, y - 0.9, "out, and written again", colour=tint(HOLD, 0.0))
