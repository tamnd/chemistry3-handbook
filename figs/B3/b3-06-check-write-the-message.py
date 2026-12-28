"""B3, Chapter 6, fig:trx-check-write. A double strand of ten invented letters; the machine reads the lower strand. Check question."""

from _b3 import page
from _b3_01 import words
from _b3_06 import MACHINE, polymerase
from _b3_strand import APART, partner, strand
from chb.figlib import FULL, figure


@figure("b3-06-check-write-the-message", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Two strands of ten letters. The upper one is G A T T G C A C C T from 5 prime to 3 prime, the lower one C T A A C G T G G A from 3 prime to 5 prime. A machine stands at the left, and its arrow points to the right.")
def check_write(c):
    page(c, FULL, 1.6)
    top = "GATTGCACCT"
    polymerase(c, 1.6, 1.8, 2.0, 2.4)
    c.arrow((1.0, 1.8), (2.3, 1.8), color=MACHINE, width=1.8)
    strand(c, 4.1, 1.0 + APART, top, False, "left")
    strand(c, 4.1, 1.0, partner(top), True, "right")
    words(c, 13.3, 1.0, "read", "left")
    words(c, 13.3, 1.0 + APART, "printed", "left")
