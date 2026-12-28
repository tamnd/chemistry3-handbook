"""B3, Chapter 8, fig:cdn-years. Words with a known order of letters, at three dates. The numbers are those of the Nobel lecture of 1968 [@nirenberg1968]."""

from _b3 import RNA, page
from _b3_01 import lines, plot
from chb.figlib import FULL, figure


@figure("b3-08-words-found-by-year", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three points: 1961 with 2 words, 1964 with 6 words, and 1966 at nearly all of the 64. No line joins them.")
def years(c):
    page(c, FULL, 2.5)
    at = plot(c, 1.4, 1.1, 11.8, 4.55, (1960, 1967), (0, 70), list(range(1960, 1968)), [0, 16, 32, 48, 64], "year", "words that one can read")
    for x, y, rows, pos, dx, dy in ((1961, 2, ["UUU and CCC,", "from messages of one letter"], "right", 0.0, 0.95), (1964, 6, ["six words with their order,", "the first ones on a filter"], "right", 0.2, 0.75), (1966, 64, ["nearly the whole list"], "left", -0.2, -0.05)):
        p = at(x, y)
        c.circle(p, 0.12, fill=RNA, color=None)
        lines(c, p[0] + dx, p[1] + dy, rows, pos)
