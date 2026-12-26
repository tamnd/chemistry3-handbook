"""B3, Chapter 7, fig:rnp-parts. The five RNAs of a spliceosome in five frames, after galej2016 and wikipediaspliceosome2026. Each disc is an RNA with its proteins."""

from _b3 import GREY, page, tint
from _b3_01 import lines, panel, words
from _b3_07 import BRANCH, INKS, INTRON
from chb.figlib import FULL, figure

INK = {"U1": "#1D4ED8", "U2": "#0F6868", "U4": "#6B7280", "U5": "#B45309", "U6": "#BE123C"}
E1, E2 = INKS["exon 1"], INKS["exon 2"]


def disc(c, x, y, name, pale=False):
    c.circle((x, y), 0.34, fill=tint(INK[name], 0.93 if pale else 0.7), color=INK[name], width=1.2, dash="dashed" if pale else "solid")
    words(c, x, y, name)


def exon(c, x, y, ink, w=0.45):
    c.rounded_rect(x, y - 0.16, x + w, y + 0.16, 0.03, fill=tint(ink, 0.4), color=ink, width=0.9)


def gene(c, x, y):
    c.segment((x + 0.45, y), (x + 2.0, y), color=INTRON, width=2.0)
    exon(c, x, y, E1)
    exon(c, x + 2.0, y, E2)
    words(c, x + 1.4, y - 0.3, "A", colour=BRANCH)


@figure("b3-07-parts-come-and-go", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Five frames. In the first one U1 sits at the first border and U2 at the letter A. In the second one U4, U5 and U6 have come. In the third one U1 and U4 go away. In the fourth one U2, U5 and U6 hold the intron, which has become a noose. In the fifth one the message is free and all parts go apart.")
def parts_come_and_go(c):
    page(c, FULL, 2.75)
    text = (("U1 and U2", "find the signs"), ("three more", "come as one"), ("U1 and U4", "leave"), ("the two steps,", "cut and seam"), ("all parts", "go away"))
    for k, rows in enumerate(text):
        x0 = 0.05 + 2.69 * k
        panel(c, x0, 0.15, x0 + 2.6, 6.8, GREY, 0.97)
        words(c, x0 + 1.3, 6.4, str(k + 1))
        lines(c, x0 + 1.3, 1.2, rows)
        x, y = x0 + 0.08, 2.75
        if k < 3:
            gene(c, x, y)
        if k == 0:
            disc(c, x + 0.7, y + 0.6, "U1")
            disc(c, x + 1.45, y + 0.6, "U2")
        if k == 1:
            disc(c, x + 0.7, y + 0.6, "U1")
            disc(c, x + 1.45, y + 0.6, "U2")
            for n, (u, v) in {"U5": (0.5, 1.9), "U4": (1.95, 1.9), "U6": (1.22, 1.9)}.items():
                disc(c, x + u, y + v, n)
        if k == 2:
            disc(c, x + 0.75, y + 0.6, "U6")
            disc(c, x + 1.47, y + 0.6, "U2")
            disc(c, x + 0.4, y + 1.3, "U5")
            for u, n in ((0.6, "U1"), (1.8, "U4")):
                disc(c, x + u, y + 2.75, n, True)
                c.arrow((x + u, y + 1.75), (x + u, y + 2.35), color=INK[n], width=1.0)
        if k == 3:
            exon(c, x + 0.05, y, E1)
            c.circle((x + 1.25, y + 0.75), 0.42, fill="white", color=INTRON, width=2.0)
            c.segment((x + 1.45, y + 0.38), (x + 2.0, y), color=INTRON, width=2.0)
            c.circle((x + 1.45, y + 0.38), 0.09, fill=BRANCH, color=BRANCH, width=0.5)
            exon(c, x + 2.0, y, E2)
            c.arrow((x + 0.6, y), (x + 1.85, y), color=BRANCH, width=1.0)
            for n, (u, v) in {"U5": (0.4, 1.0), "U6": (0.85, 1.65), "U2": (1.65, 1.65)}.items():
                disc(c, x + u, y + v, n)
        if k == 4:
            exon(c, x + 0.75, y, E1)
            exon(c, x + 1.2, y, E2)
            c.circle((x + 1.0, y + 1.1), 0.34, fill="white", color=INTRON, width=2.0)
            c.segment((x + 1.2, y + 0.82), (x + 1.85, y + 0.7), color=INTRON, width=2.0)
            c.circle((x + 1.2, y + 0.82), 0.09, fill=BRANCH, color=BRANCH, width=0.5)
            for n, (u, v) in {"U5": (0.4, 2.2), "U6": (1.22, 2.75), "U2": (2.0, 2.2)}.items():
                disc(c, x + u, y + v, n, True)
