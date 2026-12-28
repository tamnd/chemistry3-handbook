"""B3, Chapter 8, fig:cdn-summary. Four frames: three letters, no commas, two names, good neighbours."""

from _b3 import GREY, WRONG, page
from _b3_01 import lines, panel, words
from _b3_08 import block, carrier, word_strip
from chb.figlib import FULL, figure


@figure("b3-08-summary-code", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four frames. Three: the numbers 4, 16 and 64, and 64 is enough. No commas: a line of letters with frames, and one letter in red that shifts them. Two names: a transfer RNA with its word and its amino acid. Good neighbours: the four words of leucine that begin with CU.")
def summary_code(c):
    page(c, FULL, 2.55)
    text = (("three letters", "64 words for", "21 meanings"), ("no commas", "the start fixes", "all words"), ("two names", "an enzyme joins", "both ends"), ("good neighbours", "many changes", "do little"))
    for k, (title, *rows) in enumerate(text):
        x0 = 0.06 + 3.37 * k
        panel(c, x0, 0.15, x0 + 3.25, 6.3, GREY, 0.97)
        words(c, x0 + 1.62, 5.85, title)
        lines(c, x0 + 1.62, 1.1, rows)
        if k == 0:
            for j, (n, t) in enumerate(((1, "4"), (2, "16"), (3, "64"))):
                word_strip(c, x0 + 0.35, 4.75 - 1.1 * j, "GAU"[:n], w=0.4, frames=False)
                words(c, x0 + 2.75, 4.75 - 1.1 * j, t, "left", "ink" if n == 3 else "mutedtext")
        if k == 1:
            word_strip(c, x0 + 0.27, 4.6, "GAUCUGA", w=0.39, first=0)
            word_strip(c, x0 + 0.27, 3.0, "GAAUCUG", w=0.39, first=0, hot=(2,), up=WRONG)
        if k == 2:
            carrier(c, x0 + 0.75, 2.45, "AAG", "F", s=0.82)
        if k == 3:
            block(c, x0 + 0.72, 5.0, "CU", w=1.8, line=0.72)
