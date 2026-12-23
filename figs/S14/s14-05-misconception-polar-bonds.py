"""S14, Chapter 5, fig:une-misconception-polar-bonds. Carbon dioxide with two different ends, crossed out, and as it is."""

from _s14_05 import BAD, MARK, ball, delta, page, rule, stick, words
from chb.figlib import WIDE, figure


@figure("s14-05-misconception-polar-bonds", size=(WIDE, 1.45), kind="drawing",
        alt="Left, carbon dioxide with delta plus at one O and delta minus at the other O, under a cross. Right, carbon dioxide with delta minus at both "
            "O and delta plus at C, with a tick.")
def polar(c):
    page(c, WIDE, 1.45)
    for x, signs in ((2.75, ("+", "", "-")), (8.05, ("-", "+", "-"))):
        for s in (-1, 1):
            stick(c, (x, 1.75), (x + s * 1.45, 1.75), 2)
        for s, e, sign in zip((-1, 0, 1), "OCO", signs, strict=True):
            ball(c, (x + 1.45 * s, 1.75), e, 0.4 if s else 0.38)
            if sign:
                delta(c, (x + 1.45 * s, 2.55), sign)
    r = 0.2
    for s in (-1, 1):
        c.segment((2.75 - r, 3.2 - s * r), (2.75 + r, 3.2 + s * r), color=BAD, width=2.2)
    c.path([(8.05 - r, 3.2), (8.05 - 0.3 * r, 3.2 - 0.8 * r), (8.05 + r, 3.2 + r)], color="#15803D", width=2.2)
    words(c, (2.75, 0.55), "two different ends", size="footnotesize", colour=BAD)
    words(c, (8.05, 0.55), "two equal ends", size="footnotesize", colour=MARK)
    rule(c, 5.4, 0.3, 3.4)
