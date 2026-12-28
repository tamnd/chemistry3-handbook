"""M1, Chapter 14: what went into three uses in 2015 and what came out."""

from _m1_14 import ONE, TWO, USES, bar, page, words

from chb.figlib import FULL, figure

H = 2.25


@figure("m1-14-check-the-flow", size=(FULL, H), aspect="auto", kind="graph",
        alt="Pairs of bars in million tonnes. Packaging: 146 in, 141 out. Buildings: 65 in, 12 out. All the rest: 196 in, 149 out.")
def three_uses(c):
    page(c, FULL, H)
    for k, (name, came, went) in enumerate(USES):
        y = 4.55 - 1.5 * k
        words(c, 2.4, y, name, "ink", "left")
        for dy, n, ink in ((0.29, came, ONE), (-0.29, went, TWO)):
            bar(c, 2.6, y + dy - 0.24, 2.6 + 0.045 * n, y + dy + 0.24, ink)
            words(c, 2.6 + 0.045 * n + 0.15, y + dy, str(n), ink, "right")
    c.segment((2.6, 0.8), (2.6, 5.3), color="ink", width=0.9)
    words(c, 9.0, 3.3, "above: went into use", ONE, "right")
    words(c, 9.0, 2.8, "below: came out as waste", TWO, "right")
    words(c, 6.7, 0.3, "million tonnes in 2015", "mutedtext")
