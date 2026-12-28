"""B3, Chapter 6, fig:trx-problem-start. An invented text of 120 letters with one start. Problem."""

from _b3 import page
from _b3_01 import words
from _b3_06 import SEARCH, mono
from chb.figlib import FULL, figure


@figure("b3-06-problem-find-the-start", size=(FULL, 1.15), aspect="auto", kind="drawing",
        alt="A text of 120 letters in three rows of forty. Row 1: " + SEARCH[:40] + ". Row 2: " + SEARCH[40:80] + ". Row 3: " + SEARCH[80:] + ".")
def problem_start(c):
    page(c, FULL, 1.15)
    p = 0.29
    for j in range(3):
        y = 2.0 - 0.6 * j
        words(c, 1.0, y, str(40 * j + 1), "left", "mutedtext", size="footnotesize")
        mono(c, 1.4, y, SEARCH[40 * j:40 * j + 40], p)
    for k in range(9, 40, 10):
        words(c, 1.4 + k * p, 2.55, str(k + 1), colour="mutedtext", size="scriptsize")
