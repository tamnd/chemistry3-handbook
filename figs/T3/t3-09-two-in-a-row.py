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
    stops = [("100\nharmful", 1.3), ("test 1\nfinds 8 in 10", 4.4), ("80\nleft", 7.0), ("test 2\nfinds 8 in 10", 9.8), ("64\nleft", 12.4)]
    for lab, x in stops:
        words(c, x, y, lab.split("\n"), colour="ink", size="small")
    for x0, x1 in ((2.1, 3.4), (5.2, 6.2), (7.8, 8.8), (10.6, 11.6)):
        arrow(c, [(x0, y), (x1, y)], colour=GREY)
    words(c, 4.4, y - 1.2, "20 slip past", colour=WRONG, size="small")
    words(c, 9.8, y - 1.2, "16 more slip past", colour=WRONG, size="small")
    words(c, 12.4, y + 1.1, "64 of 100 = 0.64", colour=RIGHT, size="small")
    says(c, 13.2, 0.4, "computed as 0.80 times 0.80 is 0.64")
