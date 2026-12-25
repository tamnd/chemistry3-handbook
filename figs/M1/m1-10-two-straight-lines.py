"""M1, Chapter 10: two straight lines."""

import math

from _m1_10 import ONE, dot, page, tests, words

from chb.figlib import FULL, figure


H = 2.45


@figure("m1-10-two-straight-lines", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left: the logarithm of the monomer ratio against the time in half-lives is a straight line through zero, 0.69 at 1 and 2.77 at 4. Right: the mean "
            "length against the conversion is a straight line through zero up to 100 units.")
def two_lines(c):
    page(c, FULL, H)
    f, g = tests(c, (1.0, 1.25, 6.0, 5.1), (8.0, 1.25, 13.0, 5.1), time=(0, 1, 2, 3, 4), x="time in half-lives")
    f.curve(lambda t: math.log(2) * t, 0, 4, color=ONE, width=1.9, n=2)
    g.curve(lambda x: 100 * x, 0, 1, color=ONE, width=1.9, n=2)
    for t in (1, 2, 3, 4):
        dot(c, f(t, math.log(2) * t))
        dot(c, g(1 - 0.5 ** t, 100 * (1 - 0.5 ** t)))
    words(c, *f(0.25, 2.55), "no growing", ONE, "right")
    words(c, *f(0.25, 2.2), "end is lost", ONE, "right")
    words(c, *g(0.06, 102), "no chain", ONE, "right")
    words(c, *g(0.06, 88), "is added", ONE, "right")
