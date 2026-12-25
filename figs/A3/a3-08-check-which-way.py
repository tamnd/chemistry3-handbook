"""A3, Chapter 8, fig:ppr-check-way. A plate of silica with three substances of different polarity."""

from _a3_08 import FIRST, SECOND, THIRD, lines, model, page, strip, words

from chb.figlib import FULL, figure

H = 2.9


@figure("a3-08-check-which-way", size=(FULL, H), kind="drawing",
        alt="A silica plate that ran in a hardly polar liquid. Lowest, at 0.1, a spot with the words: three OH groups. In the middle, at 0.4, one with the words: "
            "one C=O group. High up, at 0.85, one with the words: only C and H.")
def way(c):
    page(c, FULL, H)
    at = strip(c, 3.2, 1.15, 2.6, 0.087, front=60, spots=((6, FIRST), (24, THIRD), (51, SECOND)), low=-9, high=68)
    for mm, t, ink in ((6, "three OH groups", FIRST), (24, "one C=O group", THIRD), (51, "only C and H atoms", SECOND)):
        c.segment((3.6, at(mm)), (5.2, at(mm)), color=ink, width=0.8, dash="dashed")
        words(c, 5.35, at(mm), t, ink, "right")
    words(c, 1.7, at(60), "front", "mutedtext", "left")
    words(c, 1.7, at(0), "start", "mutedtext", "left")
    lines(c, 9.6, 6.4, ("silica, in a liquid", "that is hardly polar"), pos="right")
    model(c, 13.3, 0.4)
