"""M1, Chapter 5, fig:flr-flory-1936. A chance for each length, or one chance for all."""

from _m1_05 import ONE, TWO, WRONG, dots, page, panel, squares, words

from chb.figlib import FULL, figure


@figure("m1-05-flory-1936", size=(FULL, 2.35), kind="story",
        alt="Two panels. Left, with the title a chance for each length: three chains of 2, 6 and 12 squares with different signs p 2, p 6 and p 12 at their ends. Right, with the title one chance for all: the same three chains, and each one has the same p at its end. Below: 1934, Flory comes to DuPont, and 1936, the paper.")
def thought(c):
    page(c, FULL, 2.35)
    for x0, title, ink, marks in ((0.15, "a chance for each length?", WRONG, ("$p_2$", "$p_6$", "$p_{12}$")), (6.75, "one chance for all", ONE, ("$p$", "$p$", "$p$"))):
        panel(c, x0, 1.35, x0 + 6.3, 5.0)
        words(c, x0 + 3.15, 5.4, title)
        for k, (n, t) in enumerate(zip((2, 6, 12), marks, strict=True)):
            y = 4.4 - 1.1 * k
            x1 = squares(c, x0 + 0.4, y, n, 0.36, ONE)
            dots(c, (x1, y), 1)
            words(c, x1 + 0.95, y, t, ink)
    words(c, 3.3, 0.75, "1934: Flory comes to DuPont")
    c.arrow((5.95, 0.75), (7.1, 0.75), color="muted", width=1.1)
    words(c, 9.9, 0.75, "1936: the paper with the distribution", TWO)
