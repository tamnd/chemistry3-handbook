"""B3, Chapter 12, fig:pcr-arrows-on-gene. The two primers of Table H on the gene and on the message, to one scale."""

from _b3 import GREY, PROTEIN, page, tint
from _b3_01 import words
from _b3_12 import TO_LEFT, TO_RIGHT, way
from _b3_numbers import START, STOP, TO_THE_LEFT, TO_THE_RIGHT, in_message, message, pieces
from _b3_strand import gene_line
from chb.figlib import FULL, figure

W = 12.4


@figure("b3-12-arrows-on-our-gene", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two lines to the same scale. Above the gene of 1431 letters with three exons and two introns; a red arrow at letter 307 points to the right, a blue one at letter 1330 points to the left, and 1024 pairs lie between their outer ends. Below the message of 465 letters without introns; the same two arrows enclose 237 pairs.")
def arrows(c):
    page(c, FULL, 2.6)
    at = gene_line(c, 0.6, 4.5, W, height=0.45, marks=False)
    s = W / 1430
    a, b = TO_THE_RIGHT[1], TO_THE_LEFT[2]
    def arrows_at(xa, xb, y, text):
        way(c, xa, xa + 0.42, y + 0.42, TO_RIGHT, 0.12)
        way(c, xb, xb - 0.42, y + 0.42, TO_LEFT, 0.12)
        for x in (xa, xb):
            c.segment((x, y + 0.42), (x, y + 1.0), color=GREY, width=0.7)
        c.arrow((xa, y + 0.95), (xb, y + 0.95), color=GREY, width=0.8, both=True)
        words(c, (xa + xb) / 2, y + 1.22, text)
    arrows_at(at(a), at(b), 4.5, f"{b - a + 1} pairs of the gene")
    x0, y = 4.2, 1.1
    def on(n):
        return x0 + s * (n - 1)
    for name, (p, q) in pieces().items():
        if name.startswith("exon"):
            c.polygon([(on(in_message(p)), y - 0.22), (on(in_message(q) + 1), y - 0.22), (on(in_message(q) + 1), y + 0.22), (on(in_message(p)), y + 0.22)], fill=tint(PROTEIN, 0.75), color=PROTEIN, width=0.8)
            u, v = max(p, START), min(q, STOP)
            if u < v:
                c.polygon([(on(in_message(u)), y - 0.22), (on(in_message(v) + 1), y - 0.22), (on(in_message(v) + 1), y + 0.22), (on(in_message(u)), y + 0.22)], fill=PROTEIN, color=PROTEIN, width=0.8)
    arrows_at(on(in_message(a)), on(in_message(b)), y, f"{in_message(b) - in_message(a) + 1} pairs of the message")
    words(c, 0.6, 6.3, "the gene, 1431 letters", "right", "mutedtext")
    words(c, 0.6, y, "the message, 465 letters", "right", "mutedtext")
    if len(message()) != 465 or b - a + 1 != 1024:
        raise ValueError("the numbers of the text do not agree with the gene")
