"""T2, Chapter 1, fig:stw-squares-add-up. The square of the place after a step to the right and after a step to the left."""

from _t2 import GREY, RIGHT, SUGAR, WRONG, words
from _t2_01 import page, rect

from chb.figlib import FULL, figure


@figure("t2-01-squares-add-up", size=(FULL, 2.75), kind="drawing",
        alt="Two squares with the side x. On the left a step to the right adds two strips and a small corner. On the right a step to "
            "the left takes two strips away, and the corner was taken twice, so it comes back once.")
def views(c):
    page(c, FULL, 2.75)
    a, s, y = 3.0, 0.75, 1.35
    x = 1.0
    rect(c, x, y, x + a, y + a, colour="ink", fill=GREY, k=0.8)
    rect(c, x + a, y, x + a + s, y + a, colour=RIGHT, fill=RIGHT, k=0.75)
    rect(c, x, y + a, x + a, y + a + s, colour=RIGHT, fill=RIGHT, k=0.75)
    rect(c, x + a, y + a, x + a + s, y + a + s, colour=SUGAR, fill=SUGAR, k=0.45)
    words(c, x + a / 2, y + a / 2, "$x^2$")
    words(c, x + a + s / 2, y + a / 2, "$x\\ell$")
    words(c, x + a / 2, y + a + s / 2, "$x\\ell$")
    words(c, x + a + s / 2, y + a + s / 2, "$\\ell^2$")
    words(c, x + (a + s) / 2, 6.2, "heads: one step to the right")
    words(c, x + (a + s) / 2, 0.7, "$(x+\\ell)^2 = x^2 + 2x\\ell + \\ell^2$")
    x = 7.7
    b = a - s
    rect(c, x, y, x + b, y + b, colour="ink", fill=GREY, k=0.8)
    rect(c, x + b, y, x + a, y + b, colour=WRONG, fill=None)
    rect(c, x, y + b, x + b, y + a, colour=WRONG, fill=None)
    rect(c, x + b, y + b, x + a, y + a, colour=SUGAR, fill=SUGAR, k=0.45)
    words(c, x + b / 2, y + b / 2, "what is left")
    c.arrow((x + b + 0.15, y + b / 2), (x + a + 0.75, y + b / 2), color=WRONG, width=1.0)
    words(c, x + a + 0.8, y + b / 2, ["one strip", "goes"], pos="right", colour=WRONG)
    c.arrow((x + b / 2, y + b + 0.35), (x + b / 2, y + a + 0.6), color=WRONG, width=1.0)
    words(c, x + b / 2, y + a + 0.85, "one strip goes", colour=WRONG)
    c.segment((x + a, y + a - 0.3), (x + a + 0.5, y + a), color=SUGAR, width=0.7)
    words(c, x + a + 0.55, y + a + 0.1, ["taken twice, so", "$\\ell^2$ comes back"], pos="right", colour=SUGAR)
    words(c, x + 2.0, 6.2, "tails: one step to the left")
    words(c, x + 2.0, 0.7, "$(x-\\ell)^2 = x^2 - 2x\\ell + \\ell^2$")
