"""B3, Chapter 7, fig:rnp-check-off. The seam between exon 2 and exon 3 in the message of insulin, right, and with one letter of the intron left in."""

from _b3 import GREY, page
from _b3_01 import words
from _b3_07 import BRANCH, INKS, cells
from _b3_numbers import START, in_message, message, piece
from chb.figlib import FULL, figure


@figure("b3-07-check-one-letter-off", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Two rows of letters. In the upper row the end of exon 2, GAGGACCUGCAGG, is joined to the beginning of exon 3, UGGGGCAGGUG, and brackets mark the words of three. In the lower row one more G stands between them, and there are no brackets.")
def check_one_letter_off(c):
    page(c, FULL, 2.05)
    m, seam = message().replace("T", "U"), 246
    first = 234 + (in_message(START) - 234) % 3
    left, right, extra = m[first - 1:seam], m[seam:seam + 11], piece("intron 2")[0]
    if (left, right, extra) != ("GAGGACCUGCAGG", "UGGGGCAGGUG", "G"):
        raise ValueError("the letters at the seam have changed: " + left + " " + right + " " + extra)
    x, w = 2.2, 0.42
    for y, more, name in ((3.75, "", "right"), (1.35, extra, "one too late")):
        u = cells(c, x, y, left, INKS["exon 2"], w=w, h=0.5)
        u = cells(c, u, y, more, BRANCH, hot=(0,), w=w, h=0.5) if more else u
        cells(c, u, y, right, INKS["exon 3"], w=w, h=0.5)
        words(c, 0.1, y, name, "right")
    for k in range(8):
        a = x + 3 * w * k
        c.path([(a + 0.05, 3.32), (a + 0.05, 3.18), (a + 3 * w - 0.05, 3.18), (a + 3 * w - 0.05, 3.32)], color=GREY, width=1.0)
    s = x + 13 * w
    c.segment((s, 4.15), (s, 4.6), color=BRANCH, width=1.4)
    words(c, s - 0.15, 4.45, "exon 2", "left", INKS["exon 2"])
    words(c, s + 0.15, 4.45, "exon 3", "right", INKS["exon 3"])
    words(c, s + w / 2, 0.65, "a letter of the intron", colour=BRANCH)
