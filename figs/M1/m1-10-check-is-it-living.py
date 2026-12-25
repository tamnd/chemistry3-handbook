"""M1, Chapter 10: check is it living."""

import math

from _m1_10 import dot, page, tests, words

from chb.figlib import FULL, figure


H = 3.2


@figure("m1-10-check-is-it-living", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rows of two graphs with points. Sample P: the logarithm against the time is straight, the length against the conversion bends down. Sample Q: "
            "the logarithm bends down, the length is straight.")
def is_it_living(c):
    page(c, FULL, H)
    for y, name, dead, more in ((4.75, "P", 0, 1), (1.15, "Q", 0.6, 0)):
        f, g = tests(c, (2.0, y, 6.8, y + 2.6), (8.4, y, 13.0, y + 2.6), names=False, time=(0, 1, 2, 3))
        c.label((0.55, y + 1.3), name, pos="center", gap=0)
        if name == "P":
            words(c, 1.9, 7.62, r"$\ln([\mathrm{M}]_0/[\mathrm{M}])$", pos="above right")
            words(c, 8.3, 7.62, "mean length", pos="above right")
        else:
            words(c, 4.4, 0.35, "time")
            words(c, 10.7, 0.35, "conversion")
        for t in (0.5, 1, 1.5, 2, 2.5, 3):
            v = (1 - math.exp(-dead * t)) / dead if dead else t
            dot(c, f(t, v))
            x = 1 - math.exp(-v)
            dot(c, g(x, 100 * x / (1 + more * x)))
