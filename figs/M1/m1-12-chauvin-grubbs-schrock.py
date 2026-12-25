"""M1, Chapter 12, fig:rop-story. Four years in the story of metathesis."""

from _m1_12 import FULL, GREY, ONE, TWO, W, figure, lines, page, words

YEARS = ((1970, 1.7, ["Yves Chauvin", "the square with a metal"], ONE), (1990, 5.8, ["Richard Schrock", "molybdenum"], TWO),
         (1992, 9.0, ["Robert Grubbs", "ruthenium"], TWO), (2005, 12.0, ["the Nobel prize", "for all three"], ONE))


@figure("m1-12-chauvin-grubbs-schrock", size=(FULL, 1.45), kind="graph",
        alt="A line of time from 1970 to 2005. 1970: Yves Chauvin, the square with a metal. 1990: Richard Schrock, a compound of molybdenum. 1992: Robert Grubbs, a compound of ruthenium. 2005: the Nobel prize for all three.")
def f(c):
    page(c, FULL, 1.45)

    def x(t):
        return 1.0 + (W - 2.0) * (t - 1970) / 35
    y = 3.0
    c.segment((x(1968.5), y), (x(2006.5), y), color="ink", width=1.6)
    for t in range(1970, 2006, 5):
        c.segment((x(t), y - 0.08), (x(t), y + 0.08), color="ink", width=1.0)
        if t % 10 == 0:
            words(c, x(t), y + 0.32, str(t), GREY)
    for t, xt, rows, colour in YEARS:
        c.circle((x(t), y), 0.12, fill=colour, color=colour)
        c.path([(x(t), y - 0.12), (xt, 1.75)], color=colour, width=0.9)
        words(c, xt, 1.45, r"\textbf{" + str(t) + "}", colour)
        lines(c, xt, 0.75, rows)
