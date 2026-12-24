"""P6, Chapter 1, fig:thr-summary. What multiplies, and what becomes of it in the logarithm."""

from _p6_01 import FACTOR, FULL, GREY, MANY, log, page, tint, words

from chb.figlib import figure


@figure("p6-01-summary-count-and-logarithm", size=(FULL, 3.2), kind="map",
        alt="Two columns with five rows. Two samples: ways multiply, logarithms add. Marked things over states: N "
            "factorial over the factorials, and minus N times the sum of p ln p. A gap of the size delta: a factor "
            "e to the minus 2 N delta squared, and a parabola. Twice the room: 2 to the N, and N ln 2, which is "
            "5.76 joule per mole and kelvin. All ways together: a sum over N plus 1 distributions, and the largest "
            "one is enough.")
def f(c):
    page(c, FULL, 3.2)
    assert round(8.314462618 * log(2), 2) == 5.76
    words(c, 5.35, 7.75, "the count", color=MANY)
    words(c, 10.75, 7.75, "its logarithm", color=FACTOR)
    rows = (("two samples", r"W_1\times W_2", r"\ln W_1 + \ln W_2"),
            ("things in states", r"\frac{N!}{n_1!\,n_2!\cdots}", r"-N\sum_i p_i\ln p_i"),
            ("a gap of the share", r"\times\,\mathrm{e}^{-2N\delta^2}", r"-2N\delta^2"),
            ("twice the room", r"\times\,2^N", r"+N\ln2"),
            ("all ways together", r"\text{a sum of }N+1\text{ terms}", r"\text{the largest is enough}"))
    for i, (name, count, ln) in enumerate(rows):
        y = 6.75 - 1.32 * i
        words(c, 0.1, y, name, pos="right")
        c.rounded_rect(3.2, y - 0.5, 7.5, y + 0.5, 0.12, color=MANY, width=0.9, fill=tint(MANY, 0.92))
        c.rounded_rect(8.5, y - 0.5, 13.0, y + 0.5, 0.12, color=FACTOR, width=0.9, fill=tint(FACTOR, 0.92))
        c.arrow((7.6, y), (8.4, y), color=GREY, width=1.2)
        c.label((5.35, y), count, pos="center")
        c.label((10.75, y), ln, pos="center")
    words(c, 6.7, 0.4, "multiply on the left, add on the right", color=GREY)
