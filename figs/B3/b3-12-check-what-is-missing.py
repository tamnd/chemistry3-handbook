"""B3, Chapter 12, fig:pcr-check-missing. Four glasses; in each of them one part is missing."""

from _b3 import table
from _b3_01 import words
from _b3_12 import page, tube
from chb.figlib import FULL, figure


@figure("b3-12-check-what-is-missing", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Four tubes A, B, C and D over a table. A has a pattern, two primers and letters, but no polymerase. B has no letters. C has only one of the two primers. D has no pattern.")
def check_missing(c):
    page(c, FULL, 2.3)
    rows = [["", "", "", "", ""], ["pattern", "+", "+", "+", "-"], ["two primers", "+", "+", "only one", "+"], ["the four letters", "+", "-", "+", "+"], ["polymerase", "-", "+", "+", "+"]]
    table(c, 0.3, 3.05, [3.0, 2.5, 2.5, 2.5, 2.5], rows)
    for k, name in enumerate("ABCD"):
        x = 4.55 + 2.5 * k
        tube(c, x, 2.75, h=2.2)
        words(c, x, 5.4, "glass " + name)
