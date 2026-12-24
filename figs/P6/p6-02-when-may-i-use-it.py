"""P6, Chapter 2, fig:bol-when-may-i. The four questions of the section as a list with a way out for each no."""

from _p6_02 import ENERGY, FACTOR, FULL, SMALL, STORE, arrow, page, rect, words

from chb.figlib import figure


@figure("p6-02-when-may-i-use-it", size=(FULL, 3.1), kind="map",
        alt="Four questions in a column with an arrow for yes that leads down. Is the store large? If no, count "
            "the store. Is the sample at rest? If no, there is no temperature. Has the thing an energy of its own? "
            "If no, take a larger thing. Are there many more states than molecules? If no, see Chapter 4. At the "
            "end stands: use the factor.")
def f(c):
    page(c, FULL, 3.1)
    rows = (("Is the store large?", "count the ways of the store"), ("Is the sample at rest?", "it has no temperature"),
            ("Has the thing an energy of its own?", "take a larger thing"), ("More states than molecules?", "go to Chapter 4"))
    for i, (q, no) in enumerate(rows):
        y = 6.6 - 1.5 * i
        rect(c, 0.5, y, 6.9, y + 0.85, color=STORE, fill=STORE, k=0.9)
        words(c, 3.7, y + 0.42, q)
        arrow(c, (6.95, y + 0.42), (8.35, y + 0.42), color=ENERGY)
        words(c, 7.6, y + 0.68, "no", color=ENERGY, size=SMALL)
        words(c, 8.5, y + 0.42, no, pos="right", color=ENERGY)
        arrow(c, (3.7, y - 0.03), (3.7, y - 0.6), color=FACTOR)
        words(c, 3.85, y - 0.32, "yes", pos="right", color=FACTOR, size=SMALL)
    rect(c, 1.9, 0.6, 5.5, 1.45, color=FACTOR, fill=FACTOR, k=0.85, width=1.2)
    words(c, 3.7, 1.02, "Use the factor.", color=FACTOR)
