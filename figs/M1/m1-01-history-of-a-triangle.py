"""M1, Chapter 1, fig:btl-history-of-a-triangle. The sign in 1988, 2008 and 2013."""

from _m1_01 import lines, page, triangle, words

from chb.figlib import FULL, figure

YEARS = ((2.4, 1988, True, ("the trade group of the makers", "starts the code")), (6.73, 2008, True, ("ASTM International", "takes over the rules")), (11.1, 2013, False, ("the arrows go,", "a plain triangle stays")))


@figure("m1-01-history-of-a-triangle", size=(FULL, 1.6), kind="story",
        alt="A line with three years. 1988: a triangle of three arrows with the number 5; the trade group of the makers starts the code. 2008: the same sign; ASTM International takes over the rules. 2013: a plain triangle with the number 5; the arrows go.")
def years(c):
    page(c, FULL, 1.6)
    c.arrow((0.5, 1.9), (13.1, 1.9), color="ink")
    for x, year, arrows, t in YEARS:
        triangle(c, x, 3.0, 0.75, "5", arrows=arrows)
        c.circle((x, 1.9), 0.08, fill="ink")
        words(c, x, 1.5, str(year), "accent")
        lines(c, x, 0.7, t)
