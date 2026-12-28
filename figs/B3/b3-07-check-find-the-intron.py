"""B3, Chapter 7, fig:rnp-check-find. A piece of a gene of 18 letters and its message of 7. The intron is GTAACGTTTAG, letters 5 to 15. Invented for this page."""

from _b3 import note, page
from _b3_01 import words
from _b3_strand import strand
from chb.figlib import FULL, figure

GENE, MESSAGE = "TCAGGTAACGTTTAGCTA", "UCAGCUA"


@figure("b3-07-check-find-the-intron", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A strand of 18 letters, TCAGGTAACGTTTAGCTA, and below it a shorter strand of seven letters, UCAGCUA.")
def find_the_intron(c):
    page(c, FULL, 2.3)
    if (GENE[:4] + GENE[15:]).replace("T", "U") != MESSAGE or GENE[4:6] + GENE[13:15] != "GTAG":
        raise ValueError("the message does not come from the gene")
    words(c, 0.2, 5.3, "a piece of the gene", "right", "mutedtext")
    strand(c, 0.95, 3.55, GENE, pitch=0.68)
    words(c, 0.2, 2.3, "the message", "right", "mutedtext")
    strand(c, 0.95, 0.65, MESSAGE, pitch=0.68)
    note(c, 13.3, 0.4)
