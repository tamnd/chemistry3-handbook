"""B3, Chapter 11, fig:gtl-same-on-both. GAATTC with its partner; the marks show where each strand is cut."""

from _b3 import page
from _b3_01 import words
from _b3_11 import APART, SEAM
from _b3_strand import duplex
from chb.figlib import FULL, figure


@figure("b3-11-same-on-both-strands", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="The double strand GAATTC. Above, from the left, stands 5 prime, G, A, A, T, T, C, 3 prime. Below, from the left, stands 3 prime, C, T, T, A, A, G, 5 prime. A red mark points between G and A on the upper strand, and another one between A and G on the lower strand.")
def same(c):
    page(c, FULL, 1.75)
    pitch, x, y = 1.0, 4.2, 1.35
    duplex(c, x, y, "GAATTC", pitch=pitch)
    for k, v, d in ((0.27, y + APART, 1), (4.73, y, -1)):
        p = x + k * pitch
        c.arrow((p, v + d * 0.85), (p, v + d * 0.2), color=SEAM, width=1.8)
        words(c, p - d * 0.15, v + d * 0.68, "cut", "left" if d > 0 else "right", SEAM)
    words(c, 1.6, y + APART, "read this way:")
    c.arrow((0.6, y + APART - 0.42), (2.6, y + APART - 0.42), width=1.2)
    words(c, 11.9, y + 0.45, "and this way:")
    c.arrow((12.9, y), (10.9, y), width=1.2)
