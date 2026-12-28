"""T3, Chapter 9, fig:dlt-two-in-a-row. Two tests run so a molecule must be caught by both: each finds 80 of 100, so the pair finds
80 percent of 80, which is 64 of 100. Running two tests in a row does not add their strengths; it multiplies what each misses."""

from _t3 import GREY, RIGHT, WRONG, arrow, page, says, words
from _t3_09 import two_in_a_row
from chb.figlib import figure


@figure("t3-09-two-in-a-row", size=(5.3, 2.4), kind="drawing",
        alt="Left to right: 100 harmful molecules enter the first test, which finds 80 and misses 20. The 80 found enter the second "
            "test, which finds 80 percent of them, that is 64, and misses 16. So two tests in a row, each finding 80 of 100, "
            "together find 64 of 100.")
def two(c):
    page(c, 5.3, 2.4)
    y = 3.6
    assert round(two_in_a_row(0.80), 2) == 0.64
    stops = [("100\nharmful", 1.2), ("test 1\nfinds 8 in 10", 4.2), ("80\nleft", 6.9), ("test 2\nfinds 8 in 10", 9.7), ("64\nleft", 12.2)]
    for lab, x in stops:
        words(c, x, y, lab.split("\n"), colour="ink", size="small")
    for x0, x1 in ((1.9, 3.1), (5.3, 6.4), (7.4, 8.6), (10.8, 11.7)):
        arrow(c, [(x0, y), (x1, y)], colour=GREY)
    words(c, 4.2, y - 1.2, "20 slip past", colour=WRONG, size="small")
    words(c, 9.7, y - 1.2, "16 more slip past", colour=WRONG, size="small")
    words(c, 11.4, y + 1.1, "64 of 100 = 0.64", colour=RIGHT, size="small")
    says(c, 13.2, 0.4, "computed as 0.80 times 0.80 is 0.64")
