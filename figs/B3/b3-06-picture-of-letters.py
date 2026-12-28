"""B3, Chapter 6, fig:trx-letter-heights. The shares of the letters T, A, T, A, A, T at the -10 box of E. coli (Wikipedia, Pribnow box); the dashed line is one letter of four."""

from _b3 import EDGE, page, tint
from _b3_01 import plot, words
from _b3_06 import RIGHT_BOX, SHARES
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-06-picture-of-letters", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Six columns for the letters T, A, T, A, A, T with the heights 82, 89, 52, 59, 49 and 89 percent. A dashed line at 25 percent shows chance.")
def picture_of_letters(c):
    page(c, FULL, 2.35)
    at = plot(c, 1.6, 0.75, 10.2, 4.45, (0, 6), (0, 100), (), (0, 25, 50, 75, 100), "", "percent of the beginnings")
    for k, (a, s) in enumerate(zip(RIGHT_BOX, SHARES, strict=True)):
        (x0, y0), (x1, y1) = at(k + 0.16, 0), at(k + 0.84, s)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(FILL[a], 0.25), color=FILL[a], width=0.9)
        words(c, (x0 + x1) / 2, y1 + 0.25, str(s))
        words(c, (x0 + x1) / 2, 0.42, a)
    c.segment(at(0, 25), at(6, 25), color=EDGE, width=1.2, dash="dashed")
    words(c, at(6, 25)[0] + 0.1, at(6, 25)[1], "chance", "right", "mutedtext")
