"""B3, Chapter 1, fig:tfp-where-the-gene-lies. Three looks at chromosome 11. Places after Ensembl: the gene goes from 2,159,779 to 2,161,209 and is read from right to left, so the last line is turned."""

from _b3 import EDGE, GREY, WRONG, page, tint
from _b3_01 import words
from _b3_strand import gene_line
from chb.figlib import FULL, figure

FIRST, LAST, ALL = 2159779, 2161209, 135.0e6


@figure("b3-01-where-the-gene-lies", size=(FULL, 2.85), aspect="auto", kind="map",
        alt="Three lines, each a closer look at a piece of the one above. The first is chromosome 11 with 135 million pairs, with a red mark near its left end. The second is a stretch of one million pairs with a mark in it. The third is the gene with its three boxes, 1431 pairs.")
def where_the_gene_lies(c):
    page(c, FULL, 2.85)
    x0, w = 0.5, 12.6
    if LAST - FIRST + 1 != 1431:
        raise ValueError("the gene has 1431 letters")
    m = x0 + w * FIRST / ALL
    c.rounded_rect(x0, 5.55, x0 + w, 5.95, 0.18, fill=tint(GREY, 0.75), color=EDGE, width=1.0)
    c.segment((m, 5.4), (m, 6.1), color=WRONG, width=1.8)
    words(c, x0, 6.5, "chromosome 11: about 135 million pairs", "right")
    a, b = 1.7e6, 2.7e6
    g = x0 + w * (FIRST - a) / (b - a)
    c.polygon([(x0, 3.3), (x0 + w, 3.3), (x0 + w, 3.6), (x0, 3.6)], fill=tint(GREY, 0.75), color=EDGE, width=1.0)
    c.segment((g, 3.15), (g, 3.75), color=WRONG, width=1.8)
    for p, q in ((m - 0.05, x0), (m + 0.05, x0 + w)):
        c.segment((p, 5.4), (q, 3.65), color=GREY, width=0.7, dash="dashed")
    words(c, 1.6, 3.95, "one million of them, 135 times closer", "right")
    gene_line(c, x0, 0.9, w, 0.5, names=False, marks=False)
    for p, q in ((g - 0.03, x0), (g + 0.03, x0 + w)):
        c.segment((p, 3.15), (q, 1.3), color=GREY, width=0.7, dash="dashed")
    words(c, 6.8, 0.3, "the gene: 1431 pairs, 700 times closer")
