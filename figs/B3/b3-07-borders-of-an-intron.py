"""B3, Chapter 7, fig:rnp-borders. The letters at the four borders of the gene of insulin, from data/B3/insulin-gene."""

from _b3 import page
from _b3_01 import words
from _b3_07 import INKS, INTRON, cells
from _b3_numbers import gene, pieces
from chb.figlib import FULL, figure


@figure("b3-07-borders-of-an-intron", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four rows of letters. Intron 1 begins after GCAG with GTCTG and ends with CTGTCTCCCAG. Intron 2 begins after CAGG with GTGAG and ends with CACGTCCTGGCAG. The letters GT and AG at the ends of the introns are marked.")
def borders(c):
    page(c, FULL, 2.55)
    text, w = gene(), 0.37
    rows = (("intron 1", "exon 1", "exon 2"), ("intron 2", "exon 2", "exon 3"))
    for j, (name, left, right) in enumerate(rows):
        a, b = pieces()[name]
        if text[a - 1:a + 1] + text[b - 2:b] != "GTAG":
            raise ValueError("an intron without GT and AG")
        y = 5.2 - 3.0 * j
        x = cells(c, 2.6, y, text[a - 9:a - 1], INKS[left], w=w)
        x = cells(c, x, y, text[a - 1:a + 19], INTRON, hot=(0, 1), w=w)
        words(c, 0.2, y, f"{name} begins", "right")
        words(c, x + 0.15, y, "...", "right")
        y -= 1.0
        words(c, 0.2, y, f"{name} ends", "right")
        x = cells(c, 2.6, y, text[b - 20:b], INTRON, hot=(18, 19), w=w)
        x = cells(c, x, y, text[b:b + 8], INKS[right], w=w)
        words(c, 2.6 + 4 * w, 5.72 - 3.0 * j, left, colour=INKS[left])
        words(c, 2.6 + 24 * w, 3.68 - 3.0 * j, right, colour=INKS[right])
        words(c, 2.6 + 18 * w, 5.72 - 3.0 * j, name, colour=INTRON)
