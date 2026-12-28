"""B3, Chapter 8, fig:cdn-check-shift. Check question: one letter is put in and another one is taken out. Invented for this page."""

from _b3 import WRONG, page
from _b3_01 import words
from _b3_08 import CODE, beads, word_strip
from _b3_strand import end
from chb.figlib import FULL, figure

OLD = "AUGUCAGGGAAACCGCAUAGG"


@figure("b3-08-check-shift-and-repair", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two messages. The first is AUG UCA GGG AAA CCG CAU AGG with the chain M S G K P H R. In the second one an A stands after the fourth letter, and a C is missing after the twelfth letter of the old text. It is AUGUACAGGGAAACGCAUAGG, and its beads are empty.")
def check_shift(c):
    page(c, FULL, 2.7)
    new = OLD[:4] + "A" + OLD[4:12] + OLD[13:]
    words(c, 0.1, 6.1, "old", "right")
    end(c, 1.75, 6.1, "5", "left")
    mid = word_strip(c, 1.85, 6.1, OLD, w=0.5)
    beads(c, mid[0], 5.05, "".join(CODE[OLD[i:i + 3]] for i in range(0, 21, 3)), step=1.5, r=0.36)
    words(c, 0.1, 2.5, "new", "right")
    end(c, 1.75, 2.5, "5", "left")
    word_strip(c, 1.85, 2.5, new, w=0.5, hot=(4,), frames=False)
    x = 1.85 + 13 * 0.5
    c.segment((x, 2.05), (x, 2.95), color=WRONG, width=2.0)
    words(c, 1.85 + 4.5 * 0.5, 3.35, "A put in", colour=WRONG)
    words(c, x, 3.35, "C taken out here", colour=WRONG)
    c.segment((mid[0], 1.0), (mid[-1], 1.0), color="#6B7280", width=1.2)
    for m in mid:
        c.circle((m, 1.0), 0.36, fill="white", color="#6B7280", width=1.2)
        words(c, m, 1.0, "?")
