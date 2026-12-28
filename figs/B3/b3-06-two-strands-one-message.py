"""B3, Chapter 6, fig:trx-two-strands. The first twelve letters of the gene of insulin with both strands, and the message that is made on the lower one."""

from _b3 import page
from _b3_01 import words
from _b3_06 import RNA, first_letters
from _b3_strand import APART, partner, strand
from chb.figlib import FULL, figure


@figure("b3-06-two-strands-one-message", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Four rows of letters. The printed strand A G C C C T C C A G G A from 5 prime to 3 prime. The read strand T C G G G A G G T C C T from 3 prime to 5 prime. Under it the read strand again, now with the message A G C C C U C C A G G A on it.")
def two_strands(c):
    page(c, FULL, 2.45)
    top = first_letters(12)
    if top != "AGCCCTCCAGGA" or partner(top) != "TCGGGAGGTCCT":
        raise ValueError("the text has other letters")
    x, p = 4.0, 0.62
    strand(c, x, 3.75 + APART, top, False, "left", p, width=0.46)
    strand(c, x, 3.75, partner(top), True, "right", p, width=0.46)
    strand(c, x, 0.75, partner(top), True, "right", p, width=0.46)
    strand(c, x, 0.75 + APART, top.replace("T", "U"), False, "left", p, width=0.46)
    words(c, 0.1, 3.75 + APART, "printed strand", "right")
    words(c, 0.1, 3.75, "read strand", "right")
    words(c, 0.1, 0.75, "read strand", "right")
    words(c, 0.1, 0.75 + APART, "message", "right", RNA)
    c.arrow((x + 7.9, 0.75 + APART / 2), (x + 9.1, 0.75 + APART / 2), color=RNA, width=1.6)
    words(c, x + 8.5, 0.75 + APART / 2 - 0.4, "it grows", colour=RNA)
