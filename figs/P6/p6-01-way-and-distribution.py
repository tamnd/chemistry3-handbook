"""P6, Chapter 1, fig:thr-way-and-distribution. A throw of five squares with names, and what is left without the names."""

from _p6_01 import FULL, GREY, MANY, WAY, page, square, ways, words

from chb.figlib import figure


@figure("p6-01-way-and-distribution", size=(FULL, 1.75), kind="drawing",
        alt="Left: five squares with the names a to e; a, c and d show their dot, b and e do not. An arrow with "
            "the words forget the names leads to the right, where only two numbers are left: 3 with dot and 2 "
            "without, one of 10 ways.")
def f(c):
    page(c, FULL, 1.75)
    up = [True, False, True, True, False]
    assert ways(up.count(True), up.count(False)) == 10
    words(c, 2.35, 4.0, "The way")
    for i, m in enumerate(up):
        square(c, 0.15 + 0.95 * i, 2.2, m, a=0.62)
        c.label((0.15 + 0.95 * i + 0.31, 2.15), "abcde"[i], pos="below", color=WAY)
    words(c, 2.35, 1.05, "each name with its state")
    c.arrow((5.2, 2.5), (8.2, 2.5), color=GREY, width=1.2)
    words(c, 6.7, 2.95, "forget the names", color=GREY)
    words(c, 10.9, 4.0, "The distribution")
    for y, m, s in ((2.85, True, "3 with a dot"), (1.85, False, "2 without")):
        square(c, 9.3, y, m, a=0.62, colour=MANY)
        words(c, 10.1, y + 0.31, s, pos="right", color=MANY)
    words(c, 10.9, 1.05, "one of 10 ways to get it")
