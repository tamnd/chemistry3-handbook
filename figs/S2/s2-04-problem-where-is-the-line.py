"""S2, Chapter 4, fig:boa-problem-where-is-the-line. Three cups, one is right."""

from _s2 import cards, page
from _s2_04 import cup

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-problem-where-is-the-line", size=(FULL, 1.9), kind="drawing",
        alt="Three clear cups with ice and a red line. A: the ice is under the line. B: the ice is over the line. C: the ice is at the line.")
def problem_where_is_the_line(c):
    page(c, FULL, 1.9)
    for a, level in zip(cards(c, 1.9, "ABC", 3), (0.95, 1.4, 1.2), strict=True):
        cup(a.sub((0, 0), 1.2), level, True, 1.2, hill=0.0)
