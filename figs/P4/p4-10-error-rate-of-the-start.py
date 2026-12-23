"""P4, Chapter 10, fig:whl-error-rate-of-the-start. Four times the starts: the wrong idea and a chain with ends in pairs."""

import math

from _p4_10 import BACK, FORWARD, FULL, GREY, page, tint

from chb.figlib import figure

U = 1.05
assert math.sqrt(4) == 2


@figure("p4-10-error-rate-of-the-start", size=(FULL, 2.7), kind="graph",
        alt="Two pairs of bars for the rate of the product. Left, the wrong idea: 1 before, and 4 with four times the starts. Right, a chain with "
            "ends in pairs: 1 before, and 2 with four times the starts.")
def bars(c):
    page(c, FULL, 2.7)
    for x0, high, colour, words in ((0.4, 4, BACK, "the start is the rate (wrong)"), (7.3, 2, FORWARD, "a chain with ends in pairs")):
        c.segment((x0, 1.35), (x0 + 5.6, 1.35), width=0.8)
        for x, v, shade, name in ((x0 + 1.4, 1, GREY, "before"), (x0 + 4.2, high, colour, "4 times the starts")):
            c.polygon([(x - 0.7, 1.35), (x + 0.7, 1.35), (x + 0.7, 1.35 + U * v), (x - 0.7, 1.35 + U * v)], color=shade, fill=tint(shade, 0.45),
                      width=0.8)
            c.text((x, 1.35 + U * v + 0.3), str(v), pos="center", color=shade)
            c.text((x, 0.95), name, pos="center")
        c.text((x0 + 2.8, 0.3), words, pos="center", color=colour)
