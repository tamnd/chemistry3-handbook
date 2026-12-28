"""M2, Chapter 8, fig:mse-check-conducts. Four fillings: which two conduct?"""

from _m2_08 import FULL, axis, figure, page, rungs, say


@figure("m2-08-check-which-conducts", size=(FULL, 2.4), kind="graph",
        alt="Four pictures of bands. a: a full band, a wide gap, an empty band. b: a band that is one quarter full. c: a full band and an empty band with a small gap. d: a full band, "
            "above it a gap, and a second band that is three quarters full.")
def check(c):
    page(c, FULL, 2.4)
    axis(c, 0.6, 1.0, 5.3)
    for x, n in zip((2.3, 5.4, 8.5, 11.6), "abcd", strict=True):
        say(c, x, 0.55, n)
    rungs(c, 2.3, 1.7, 1.1, 2.5, 1, n=8)
    rungs(c, 2.3, 1.7, 4.4, 5.5, 0, n=6)
    rungs(c, 5.4, 1.7, 1.6, 4.4, 0.25, n=16)
    rungs(c, 8.5, 1.7, 1.1, 2.9, 1, n=10)
    rungs(c, 8.5, 1.7, 3.35, 5.15, 0, n=10)
    rungs(c, 11.6, 1.7, 1.1, 2.0, 1, n=5)
    rungs(c, 11.6, 1.7, 2.9, 5.1, 0.75, n=12)
