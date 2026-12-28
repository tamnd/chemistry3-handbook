"""B3, Chapter 8, fig:cdn-two-three-four. Four to the power of n against the number of meanings."""

from _b3 import RNA, WRONG, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure


@figure("b3-08-two-three-four-letters", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Four bars: 4 words of one letter, 16 of two, 64 of three and 256 of four. A line at 21 meanings runs above the first two bars and through the other two.")
def two_three_four(c):
    page(c, FULL, 2.5)
    at = plot(c, 1.5, 1.15, 8.2, 4.4, (0.4, 4.6), (0, 280), [1, 2, 3, 4], [0, 50, 100, 150, 200, 250], "letters in a word", "number of words")
    for n in range(1, 5):
        a, b = at(n - 0.28, 0), at(n + 0.28, 4**n)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(RNA, 0.55 if n == 3 else 0.82), color=RNA, width=1.0)
        words(c, at(n, 0)[0], max(b[1], at(0, 24)[1]), str(4**n), "above", gap=2)
    c.segment(at(0.4, 21), at(4.6, 21), color=WRONG, width=1.4, dash="dashed")
    words(c, 9.85, at(0, 21)[1], "21 meanings", "right", WRONG)
