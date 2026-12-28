"""B3, Chapter 7, fig:rnp-error. The short story with one arrow, and the longer one with its branches."""

from _b3 import DNA, PROTEIN, RNA, cross, page
from _b3_01 import words
from _b3_ideas import box, link
from chb.figlib import FULL, figure


@figure("b3-07-error-one-gene-one-protein", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Above, a crossed-out row: one gene, one message, one protein. Below, one gene leads to three messages. Two of them lead to the same protein, and the third one leads to another protein. An RNA without a protein stands beside them.")
def error_one_gene_one_protein(c):
    page(c, FULL, 2.9)
    a, b, d = box(c, 1.5, 6.5, 2.3, 0.75, "one gene", DNA), box(c, 5.8, 6.5, 2.3, 0.75, "one message", RNA), box(c, 10.1, 6.5, 2.3, 0.75, "one protein", PROTEIN)
    link(c, a, b)
    link(c, b, d)
    cross(c, 12.3, 6.5, 0.25)
    c.segment((0.2, 5.65), (13.2, 5.65), color="#D5D9DE", width=0.8)
    g = box(c, 1.5, 2.8, 2.3, 0.75, "one gene", DNA, True)
    m = [box(c, 5.8, v, 2.3, 0.75, t, RNA) for v, t in ((4.8, "message 1"), (3.6, "message 2"), (2.4, "message 3"))]
    p, q = box(c, 10.1, 4.2, 2.3, 0.75, "protein 1", PROTEIN), box(c, 10.1, 2.4, 2.3, 0.75, "protein 2", PROTEIN)
    r = box(c, 5.8, 1.0, 2.3, 0.75, "an RNA", RNA)
    for k in (*m, r):
        link(c, g, k)
    link(c, m[0], p)
    link(c, m[1], p)
    link(c, m[2], q)
    words(c, 7.3, 1.0, "with work of its own", "right", "mutedtext")
