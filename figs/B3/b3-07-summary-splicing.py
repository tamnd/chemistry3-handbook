"""B3, Chapter 7, fig:rnp-summary. Four stations: mark, cut, join, choose."""

from _b3 import GREY, page, tint
from _b3_01 import lines, panel, words
from _b3_07 import BRANCH, INKS, INTRON, box
from chb.figlib import FULL, figure

E1, E2 = INKS["exon 1"], INKS["exon 2"]


@figure("b3-07-summary-splicing", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four frames. Mark: a strip with GU and AG at the ends of the intron and an A inside. Cut: the first exon is free and the intron is a noose. Join: both exons are one chain and the noose is loose. Choose: three exons give a message with the middle one and a message without it.")
def summary_splicing(c):
    page(c, FULL, 2.55)
    text = (("mark", "weak signs,", "read twice"), ("cut", "the 2\u2032-OH of an A", "attacks"), ("join", "the free 3\u2032-OH", "attacks"), ("choose", "one gene,", "many messages"))
    for k, (title, *rows) in enumerate(text):
        x0 = 0.06 + 3.37 * k
        panel(c, x0, 0.15, x0 + 3.25, 6.3, GREY, 0.97)
        words(c, x0 + 1.62, 5.9, title)
        lines(c, x0 + 1.62, 1.2, rows)
        x, y = x0 + 0.2, 3.2
        if k == 0:
            box(c, x, y - 0.22, x + 0.6, y + 0.22, tint(E1, 0.6), E1)
            box(c, x + 0.6, y - 0.22, x + 2.25, y + 0.22, tint(INTRON, 0.88), INTRON)
            box(c, x + 2.25, y - 0.22, x + 2.85, y + 0.22, tint(E2, 0.6), E2)
            for u, t in ((0.85, "GU"), (1.55, "A"), (2.0, "AG")):
                words(c, x + u, y, t, colour=BRANCH)
        if k in (1, 2):
            box(c, x, y - 0.22, x + 0.6, y + 0.22, tint(E1, 0.6), E1)
            u = 0.9 if k == 1 else 1.35
            v = y if k == 1 else y + 0.55
            c.circle((x + u + 0.5, v + 0.7), 0.42, fill="white", color=INTRON, width=2.4)
            c.segment((x + u + 0.72, v + 0.33), (x + u + 1.35, v), color=INTRON, width=2.4)
            c.circle((x + u + 0.72, v + 0.33), 0.1, fill=BRANCH, color=BRANCH, width=0.5)
            e = 2.25 if k == 1 else 0.6
            box(c, x + e, y - 0.22, x + e + 0.6, y + 0.22, tint(E2, 0.6), E2)
        if k == 3:
            e3 = INKS["exon 3"]
            c.segment((x, 4.6), (x + 2.85, 4.6), color=GREY, width=1.4)
            for u, ink in ((0, E1), (1.12, E2), (2.25, e3)):
                box(c, x + u, 4.4, x + u + 0.6, 4.8, tint(ink, 0.6), ink)
            for v, inks in ((3.4, (E1, E2, e3)), (2.5, (E1, e3))):
                for j, ink in enumerate(inks):
                    box(c, x + 0.5 + 0.6 * j, v - 0.2, x + 1.1 + 0.6 * j, v + 0.2, tint(ink, 0.6), ink)
