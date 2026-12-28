"""B3, Chapter 6, fig:trx-books. The books of one transcription of the gene of insulin, 1431 letters: the DNA is the same before and after, and 1431 letters give 1430 diphosphates, since the first letter keeps its three phosphates."""

from _b3 import GREY, page
from _b3_01 import helix, panel, words
from _b3_06 import RNA
from chb.figlib import FULL, figure


def letter(c, x, y, tails=3):
    for k in range(tails):
        c.circle((x - 0.24 * (k + 1), y), 0.12, fill="#FED7AA", color="#C2410C", width=0.8)
    c.rounded_rect(x - 0.1, y - 0.14, x + 0.22, y + 0.14, 0.05, fill="#E9D5EE", color=RNA, width=0.9)


@figure("b3-06-what-goes-in-what-comes-out", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two boxes with an arrow between them. Left, what goes in: one DNA double helix, and 1431 letters of RNA with three phosphates each. Right, what comes out: the same DNA double helix, one message of 1431 letters, and 1430 diphosphates.")
def books(c):
    page(c, FULL, 2.3)
    for a, b, t in ((0.1, 6.45, "goes in"), (7.6, 13.45, "comes out")):
        panel(c, a, 0.1, b, 5.7, GREY, 0.96)
        words(c, (a + b) / 2, 5.3, t)
    c.arrow((6.6, 2.9), (7.45, 2.9), color="ink", width=1.8)
    for x in (0.5, 7.9):
        helix(c, x, 4.45, 2.5)
        words(c, x + 2.75, 4.45, "one piece of DNA", "right")
    for k in range(6):
        letter(c, 1.2 + 1.15 * (k % 2), 3.2 - 0.6 * (k // 2) - 0.1)
    words(c, 3.25, 2.75, "1431 letters", "right")
    words(c, 3.25, 2.3, "with three phosphates", "right")
    helix(c, 7.9, 2.95, 2.5, one=True)
    words(c, 10.65, 2.95, "one message,", "right", RNA)
    words(c, 10.65, 2.5, "1431 letters", "right", RNA)
    for k in range(6):
        x, y = 8.2 + 0.85 * (k % 3), 1.45 - 0.55 * (k // 3)
        for d in (0, 0.24):
            c.circle((x + d, y), 0.12, fill="#FED7AA", color="#C2410C", width=0.8)
    words(c, 10.65, 1.2, "1430 diphosphates", "right")
    words(c, 3.27, 0.5, "the DNA is on both sides", colour="mutedtext")
