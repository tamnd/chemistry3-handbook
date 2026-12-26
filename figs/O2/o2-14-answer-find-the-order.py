"""O2, Chapter 14, fig:ser-answer-order. The four pieces laid over the chain that they come from."""

from _o2_14 import IN, NOTE, OUT, page, panel, unit, words

from chb.figlib import FULL, figure

H = 1.78
CHAIN = "SGAGFV"


@figure("o2-14-answer-find-the-order", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The chain S G A G F V at the bottom. Above it lie the pieces S G and G A, one unit further each, and G F and F V. No piece covers the joint between A and the second G, and a "
            "brown dashed line marks it. A yellow flag stands at S, and a knife line behind F.")
def laid(c):
    page(c, FULL, H)
    r, d, x0 = 0.29, 1.35, 3.1

    def row(first, y, colour="muted", k=0.86):
        for j, t in enumerate(first[1]):
            x = x0 + d * (first[0] + j)
            if j:
                c.path([(x - d + r, y), (x - r, y)], color="ink", width=1.2)
            unit(c, x, y, t, colour, r, k)

    panel(c, 1.9, 0.12, 11.0, 1.08, IN, 0.95)
    row((0, CHAIN), 0.6, IN, 0.75)
    row((0, "SG"), 2.0)
    row((1, "GA"), 2.95)
    row((3, "GF"), 2.0)
    row((4, "FV"), 2.95)
    gap = x0 + 2.5 * d
    c.path([(gap, 0.2), (gap, 3.75)], color=OUT, width=1.4, dash="dashed")
    words(c, gap, 4.05, "not covered", OUT)
    cut = x0 + 4.5 * d
    c.path([(cut, 0.2), (cut, 1.45)], color=OUT, width=2.0)
    words(c, 11.2, 1.55, "the knife", OUT, "right")
    c.path([(11.1, 1.5), (cut + 0.12, 1.35)], color=OUT, width=0.8, arrow="->")
    c.path([(x0, 0.6 + r), (x0, 1.45)], color=NOTE, width=1.2)
    c.polygon([(x0, 1.45), (x0, 1.17), (x0 - 0.5, 1.31)], fill="#FACC15", color=NOTE, width=0.8)
    words(c, 0.3, 0.6, "the chain", IN, "right")
    words(c, 0.3, 2.45, "the pieces", pos="right")
