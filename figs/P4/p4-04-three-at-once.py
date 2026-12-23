"""P4, Chapter 4, fig:ste-three-at-once. The chance of a third partner against the pressure."""

import math

from _p4_04 import BACK, FORWARD, GREY, WIDE, page, pl

from chb.figlib import figure

ONE = 1e5 / (1.380649e-23 * 298.15) * 4 / 3 * math.pi * 0.37e-9 ** 3    # the mean number in the sphere at 1 bar
assert abs(ONE - 0.0052) < 0.00005


@figure("p4-04-three-at-once", size=(WIDE, 2.35), kind="graph",
        alt="The chance against the pressure, both on scales of powers of ten. A straight line rises from 1 in 1900 at 0.1 bar over 1 in "
            "190 at 1 bar to 1 in 19 at 10 bar. After that the line is dashed: there the formula is no longer good.")
def chance(c):
    page(c, WIDE, 2.35)
    f = pl.Frame(c, (-2, 2), (-5, 0), box=(1.75, 0.95, 9.9, 5.3))
    f.axes("p", r"\mathrm{chance}", "bar", "", xticks=(-2, -1, 0, 1, 2), xticklabels=("0.01", "0.1", "1", "10", "100"),
           yticks=(-5, -4, -3, -2, -1, 0), yticklabels=("$10^{-5}$", "$10^{-4}$", "$10^{-3}$", "0.01", "0.1", "1"), over=0.25)
    y = lambda x: math.log10(ONE) + x                # noqa: E731
    f.curve(y, -2, 1, color=FORWARD)
    f.curve(y, 1, 2, color=GREY, dash="dashed")
    for x, words in ((-1, "1 in 1900"), (0, "1 in 190"), (1, "1 in 19")):
        assert round(1 / (ONE * 10 ** x), -2 if x < 0 else -1 if x == 0 else 0) == (1900 if x < 0 else 190 if x == 0 else 19)
        c.point(f(x, y(x)), color=BACK if x == 0 else FORWARD, r=2.2)
        c.text(f(x, y(x)), words, pos="below right", gap=4)
