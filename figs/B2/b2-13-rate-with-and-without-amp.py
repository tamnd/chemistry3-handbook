"""B2, Chapter 13, rate with and without amp."""

from _b2_13 import CLOSED, GREY, UP, curve, dot, graph, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("b2-13-rate-with-and-without-amp", size=(FULL, H), kind="graph",
        alt="Two S-shaped curves of the rate against the amount of fructose 6-phosphate. The curve with AMP rises early, the one with much ATP rises late. At the amount 3 a dotted line meets the first at 0.70 and the second at 0.09.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 12), (0, 1), (1.3, 1.3, 12.9, 5.6), range(0, 13, 2), (0, 0.25, 0.5, 0.75, 1), "amount of fructose 6-phosphate, in units of the hold in shape R", "rate, share of the largest", yl=("0", "0.25", "0.5", "0.75", "1"), down=0.9)

    def rate(a, bias):
        return a * (1 + a) ** 3 / (bias + (1 + a) ** 4)

    assert (round(rate(3, 2000), 3), round(rate(3, 20), 3)) == (0.085, 0.696)
    for bias, ink in ((20, UP), (2000, CLOSED)):
        curve(c, f, lambda a: rate(a, bias), 0, 12, ink, width=2.0)
        dot(c, f(3, rate(3, bias)), ink, 0.12)
    c.segment(f(3, 0), f(3, 1), color=GREY, width=1.0, dash="dotted")
    words(c, f(4.1, 0)[0], f(0, 0.9)[1], "with AMP", UP)
    words(c, f(7.6, 0)[0], f(0, 0.42)[1], "with much ATP", CLOSED, pos="right")
    words(c, f(3.15, 0)[0], f(0, 0.62)[1], "0.70", UP, pos="right")
    words(c, f(3.15, 0)[0], f(0, 0.06)[1], "0.09", CLOSED, pos="right")
