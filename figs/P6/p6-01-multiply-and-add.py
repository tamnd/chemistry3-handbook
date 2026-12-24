"""P6, Chapter 1, fig:thr-multiply-and-add. Two samples with 6 and with 10 ways: a table of pairs, and two lengths that add."""

from _p6_01 import FACTOR, FULL, MANY, WAY, log, many_bar, page, rect, words

from chb.figlib import figure


@figure("p6-01-multiply-and-add", size=(FULL, 2.65), kind="drawing",
        alt="Above: a table of six rows and ten columns of small squares, one for each pair of ways, 60 in all. "
            "Below: a bar of the length 1.79 and a bar of the length 2.30 end to end are as long as the bar 4.09.")
def f(c):
    page(c, FULL, 2.65)
    assert (round(log(6), 2), round(log(10), 2), round(log(60), 2)) == (1.79, 2.30, 4.09)
    for i in range(10):
        for j in range(6):
            many_bar(c, 3.9 + 0.5 * i, 3.05 + 0.5 * j, 4.3 + 0.5 * i, 3.45 + 0.5 * j, step=0.14)
    words(c, 6.35, 6.4, "second sample: 10 ways", color=WAY)
    words(c, 3.6, 4.5, "first sample: 6 ways", pos="left", color=FACTOR)
    c.label((9.1, 4.75), r"6\times10 = 60", pos="right", color=MANY)
    words(c, 9.1, 4.25, "ways together", pos="right", color=MANY)
    x0, k = 3.9, 1.6
    a, b = x0 + k * log(6), x0 + k * log(60)
    rect(c, x0, 1.55, a, 2.0, color=FACTOR, fill=FACTOR)
    rect(c, a, 1.55, b, 2.0, color=WAY, fill=WAY)
    rect(c, x0, 0.85, b, 1.3, color=MANY, fill=MANY)
    c.label(((x0 + a) / 2, 1.775), "1.79", pos="center", color=FACTOR)
    c.label(((a + b) / 2, 1.775), "2.30", pos="center", color=WAY)
    c.label(((x0 + b) / 2, 1.075), "4.09", pos="center", color=MANY)
    words(c, 3.6, 1.775, "the two logarithms", pos="left")
    words(c, 3.6, 1.075, "the logarithm of 60", pos="left")
