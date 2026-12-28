"""B3, Chapter 6, fig:trx-check-score. The points of the letters of TATAAT, a tenth of the shares of the source, and three invented places. Check question."""

from _b3 import GREY, page, tint
from _b3_01 import words
from _b3_06 import MACHINE, RIGHT_BOX, SHARES, points
from _b3_strand import FILL, SIGN
from chb.figlib import FULL, figure


@figure("b3-06-check-score-a-place", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Left, a ruler with the letters T, A, T, A, A, T and under them the points 8, 9, 5, 6, 5, 9. Right, three places. a: T A T A C T. b: A A T A A C. c: T A C G T T.")
def check_score(c):
    page(c, FULL, 1.75)
    if [points(s) for s in ("TATACT", "AATAAC", "TACGTT")] != [37, 25, 26]:
        raise ValueError("the answers have other numbers")

    def row(x, y, text):
        for k, a in enumerate(text):
            c.rounded_rect(x + 0.72 * k - 0.31, y - 0.31, x + 0.72 * k + 0.31, y + 0.31, 0.06, fill=FILL[a], color=GREY, width=0.7)
            words(c, x + 0.72 * k, y, a, colour=SIGN[a])
    words(c, 0.3, 3.85, "the ruler", "right")
    c.rounded_rect(0.2, 1.35, 5.0, 3.4, 0.12, fill=tint(MACHINE, 0.92), color=MACHINE, width=0.9)
    row(0.8, 2.8, RIGHT_BOX)
    for k, s in enumerate(SHARES):
        words(c, 0.8 + 0.72 * k, 1.9, str(round(s / 10)))
    words(c, 0.3, 0.85, "points for a letter that fits", "right", "mutedtext")
    for j, (name, text) in enumerate((("a", "TATACT"), ("b", "AATAAC"), ("c", "TACGTT"))):
        y = 3.55 - 1.2 * j
        words(c, 6.9, y, name)
        row(7.8, y, text)
        c.segment((12.0, y - 0.18), (12.75, y - 0.18), color=GREY, width=0.8)
        words(c, 12.85, y, "points", "right")
