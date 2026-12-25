"""B3, Chapter 1, fig:tfp-gene-of-insulin. The gene of insulin to scale, from data/B3/insulin-gene."""

from _b3 import GREY, PROTEIN, page, tint
from _b3_01 import words
from _b3_numbers import pieces, text
from _b3_strand import gene_line
from chb.figlib import FULL, figure


@figure("b3-01-gene-of-insulin", size=(FULL, 2.0), aspect="auto", kind="map",
        alt="A line of 1431 letters with three boxes. Exon 1 has 42 letters, exon 2 has 204 and exon 3 has 219. Intron 1 between them has 179 letters and intron 2 has 787. The dark text begins in exon 2 with ATG and ends in exon 3 with TAG.")
def gene_of_insulin(c):
    page(c, FULL, 2.0)
    at = gene_line(c, 0.6, 3.1, 12.4, 0.8)
    sizes = {k: b - a + 1 for k, (a, b) in pieces().items()}
    if sum(sizes.values()) != 1431 or len(text()) != 333:
        raise ValueError("the pieces are not those of the page")
    for name, (a, b) in pieces().items():
        thin = name.startswith("intron")
        words(c, at((a + b) / 2), 2.83 if thin else 1.95, str(sizes[name]), colour="mutedtext" if thin else "ink")
    for x, ink, t in ((0.4, PROTEIN, "text for the protein, 333 letters"), (5.95, tint(PROTEIN, 0.75), "message, but not text")):
        c.polygon([(x, 0.75), (x + 0.5, 0.75), (x + 0.5, 1.1), (x, 1.1)], fill=ink, color=PROTEIN, width=0.8)
        words(c, x + 0.65, 0.92, t, "right")
    c.segment((10.2, 0.92), (10.75, 0.92), color=GREY, width=1.4)
    words(c, 10.9, 0.92, "cut out", "right")
    words(c, 0.4, 0.3, "Numbers are letters.", "right", "mutedtext")
