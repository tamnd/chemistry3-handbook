"""B3, Chapter 8, fig:cdn-three-views. A drop in a tube, three pairs of letters, and one entry of a list of 64."""

from _b3 import EDGE, GREY, RNA, WATER, page, tint
from _b3_01 import lines, panel, words
from _b3_08 import UCAG, bead, tooth_word
from _b3_strand import FILL, SIGN
from chb.figlib import FULL, figure


@figure("b3-08-three-views-a-word", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three panels. A small tube with a clear drop. Three letters UUU of a message below three letters AAG of a transfer RNA. A field of 64 small squares with one of them marked, and beside it: UUU, Phe.")
def three_views(c):
    page(c, FULL, 2.55)
    for k, title in enumerate(("for the eye", "the molecule", "on paper")):
        panel(c, 0.1 + 4.5 * k, 0.15, 4.45 + 4.5 * k, 6.33, GREY, 0.97)
        words(c, 2.28 + 4.5 * k, 5.95, title)
    m = 2.28
    c.polygon([(m - 0.5, 4.9), (m - 0.5, 3.1), (m, 1.85), (m + 0.5, 3.1), (m + 0.5, 4.9)], fill="white", color=EDGE, width=1.4)
    c.polygon([(m - 0.3, 2.65), (m, 1.92), (m + 0.3, 2.65)], fill=WATER, color=None)
    c.rounded_rect(m - 0.62, 4.85, m + 0.62, 5.15, 0.05, fill=tint(EDGE, 0.7), color=EDGE, width=1.2)
    lines(c, m, 1.2, ("a clear drop: nobody sees", "a word in it"))
    m = 6.78
    c.segment((m, 4.1), (m, 5.3), color=RNA, width=7)
    c.segment((m, 4.1), (m, 5.3), color=tint(RNA, 0.8), width=4.6)
    tooth_word(c, m, 4.1, "AAG", pitch=0.7, w=0.6)
    lines(c, m + 0.35, 5.1, ("transfer", "RNA"), "right", RNA)
    for k in range(3):
        u = m + 0.7 * (k - 1)
        c.polygon([(u - 0.3, 2.95), (u + 0.3, 2.95), (u + 0.3, 3.45), (u - 0.3, 3.45)], fill=FILL["U"], color="white", width=0.6)
        words(c, u, 3.2, "U", colour=SIGN["U"])
        for v in (-0.1, 0.1):
            c.segment((u + v, 3.47), (u + v, 3.62), color=EDGE, width=1.0, dash="dotted")
    c.segment((m - 1.5, 2.93), (m + 1.5, 2.93), color=RNA, width=2.4)
    words(c, m, 2.5, "message", colour=RNA)
    lines(c, m, 1.2, ("three letters hold", "three partners"))
    x, y, s = 9.55, 5.2, 0.3
    for i in range(8):
        for j in range(8):
            c.polygon([(x + j * s, y - i * s), (x + (j + 1) * s, y - i * s), (x + (j + 1) * s, y - (i + 1) * s), (x + j * s, y - (i + 1) * s)],
                      fill="#B45309" if (i, j) == (0, 0) else tint(FILL[UCAG[j // 2]], 0.8), color="white", width=0.7)
    words(c, 12.55, 4.8, "UUU")
    c.arrow((12.55, 4.5), (12.55, 3.95), color="ink", width=1.0)
    bead(c, 12.55, 3.5, "F")
    lines(c, 11.28, 1.2, ("one entry of 64:", "UUU is Phe"))
