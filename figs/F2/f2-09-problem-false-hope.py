"""F2, Chapter 9, fig:tlc-problem-false-hope. One spot in one liquid, and two in another."""

from _f2_09_plate import page, plate

from chb.figlib import WIDE, figure

S, B, M = 9, 22, 35
PLATES = (("(a) one liquid", [(S, 24, 1.0), (B, 24, 1.0), (M, 24, 1.0)]),
          ("(b) another liquid", [(S, 34, 1.0), (B, 34, 1.0), (B, 17, 0.6), (M, 34, 0.7), (M, 17, 0.6)]))


@figure("f2-09-problem-false-hope", size=(WIDE, 2.75), kind="apparatus",
        alt="Two plates with the lanes S, B and M. On plate (a) each lane has one spot, and all three are at the same height. On plate (b) lane S has one spot, and lanes B and M have a second one lower down.")
def false_hope(c):
    page(c, WIDE, 2.75)
    for i, (words, spots) in enumerate(PLATES):
        x = 0.9 + 5.1 * i
        p = plate(c, (x, 0.95), 0.076, w=44, lanes=(S, B, M), names=("S", "B", "M"), spots=spots)
        c.text((p(22, 0)[0], 0.45), words, gap=0)
