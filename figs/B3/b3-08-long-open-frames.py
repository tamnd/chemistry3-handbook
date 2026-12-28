"""B3, Chapter 8, fig:cdn-open. The chance that n words of a text of chance hold no stop word, (61/64)^n. Computed."""

from _b3 import RNA, WRONG, note, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure


@figure("b3-08-long-open-frames", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve falls from 100 percent at no word to 38 percent at 20 words, 9 percent at 50 and below 1 percent at 100. A mark stands at 110 words, the length of insulin.")
def open_frames(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.6, 1.2, 11.4, 4.9, (0, 150), (0, 100), [0, 25, 50, 75, 100, 125, 150], [0, 20, 40, 60, 80, 100], "words in a row", "no stop so far, \\%")
    c.path([at(n, 100 * (61 / 64) ** n) for n in range(151)], color=RNA, width=2.0)
    for n, t in ((20, "20 words: 38 \\%"), (50, "50 words: 9 \\%")):
        p = at(n, 100 * (61 / 64) ** n)
        c.circle(p, 0.09, fill=RNA, color=None)
        words(c, p[0] + 0.15, p[1] + 0.25, t, "right")
    a, b = at(110, 2), at(110, 34)
    c.arrow(b, a, color=WRONG, width=1.3)
    words(c, b[0], b[1], "the text of insulin: 110 words, 0.5 \\%", "above", WRONG, gap=2)
    note(c, 13.0, 5.8, "computed for a text of chance")
