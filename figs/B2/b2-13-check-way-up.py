"""B2, Chapter 13, check way up."""

from _b2_13 import GREY, UP, page, panel, words

from chb.figlib import FULL, figure

H = 2.0


@figure("b2-13-check-way-up", size=(FULL, H), kind="drawing",
        alt="Four numbered lines. 1: six carbon atoms go in and six come out. 2: two CO2 are taken up, and two are given off. 3: two ATP are split, and nothing else. 4: two NADH are used.")
def f(c):
    page(c, FULL, H)
    for k, t in enumerate(("6 carbon atoms go in, and 6 come out.", r"2 CO₂ are taken up, and 2 are given off.", "2 ATP are split, and no other phosphate is spent.", "2 NADH give their electrons.")):
        y = 4.35 - 1.15 * k
        panel(c, 1.2, y - 0.43, 12.3, y + 0.43, GREY)
        words(c, 1.75, y, str(k + 1), UP)
        words(c, 2.4, y, t, pos="right")
