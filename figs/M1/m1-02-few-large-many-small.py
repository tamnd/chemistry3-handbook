"""M1, Chapter 2, fig:gnt-few-many. The same sixty pieces as small particles and as two chains, in two boxes."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, bold, figure, hexa, page, places, rect, say, snake


@figure("m1-02-few-large-many-small", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Two boxes of the same size. The left one holds sixty single rings, and many small arrows push at its right wall. The right one holds the same sixty pieces tied to two chains, and one arrow pushes at the wall.")
def few(c):
    page(c, FULL, 2.35)
    for x in (0.2, 7.1):
        rect(c, x, 0.75, x + 5.4, 5.2, GREY, "#F4F8FB", 1.4)
    for x, y in places(60, (0.5, 1.05, 5.3, 4.9), 60, 0.42):
        hexa(c, x, y, 0.13)
    snake(c, 7.8, 4.6, 30, 11, 0.28, 0.42, 0.1)
    snake(c, 8.6, 2.5, 30, 11, 0.28, 0.42, 0.1)
    for k in range(9):
        c.arrow((5.65, 1.05 + 0.48 * k), (6.2, 1.05 + 0.48 * k), color=SMALL, width=1.3)
    c.arrow((12.55, 2.97), (13.1, 2.97), color=CHAIN, width=1.3)
    say(c, 0.2, 5.6, bold("60 particles"), pos="right", color=SMALL)
    say(c, 7.1, 5.6, bold("2 particles"), pos="right", color=CHAIN)
    say(c, 6.65, 0.3, "the same mass in both boxes", color=GREY)
