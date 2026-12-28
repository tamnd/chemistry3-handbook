"""B3, Chapter 7, fig:rnp-insulin. The gene of insulin to scale, with the first and the last letter of each piece."""

from _b3 import page
from _b3_01 import words
from _b3_numbers import pieces
from _b3_strand import gene_line
from chb.figlib import FULL, figure


@figure("b3-07-insulin-with-introns", size=(FULL, 1.95), aspect="auto", kind="map",
        alt="The gene of insulin as a line of 1431 letters with three boxes. Exon 1 is short and pale, exon 2 begins just before ATG, exon 3 ends after TAG. Between them are intron 1 with 179 letters and intron 2 with 787 letters.")
def insulin(c):
    page(c, FULL, 1.95)
    at = gene_line(c, 0.5, 2.7, 12.4, 0.7, names=False)
    for name, (a, b) in pieces().items():
        m, n = at((a + b) / 2), b - a + 1
        thin = name.startswith("intron")
        words(c, m, 2.25 if thin else 1.95, name if not thin else name, colour="mutedtext" if thin else "ink")
        words(c, m, 1.8 if thin else 1.5, f"{n}", colour="mutedtext" if thin else "ink")
    for n in (1, 43, 222, 426, 1213, 1431):
        c.segment((at(n), 0.95), (at(n), 1.1), color="ink", width=0.9)
        words(c, at(n) + (0.12 if n == 43 else -0.12 if n == 1 else 0), 0.9, f"{n}", "below")
    c.segment((at(1), 1.1), (at(1431), 1.1), color="ink", width=0.9)
    words(c, 12.9, 4.6, "in the middle of the pieces: how many letters each has", "left", "mutedtext")
