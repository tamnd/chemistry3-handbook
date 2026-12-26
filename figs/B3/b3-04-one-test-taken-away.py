"""B3, Chapter 4, fig:rpl-one-test-away. New mutations for one pair and one copying in four kinds of cells (Niccum 2018), and what the product would give when both tests are missing."""

import math

from _b3 import page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

INK = "#1E3A8A"
RATES = (("all three tests", 2.1e-10, "1"), ("no mismatch repair", 2.4e-8, "120"), ("no second look", 8.4e-7, "4000"), ("neither of the two", 1.25e-6, "6000"))
LAW = 2.1e-10 * 120 * 4000


@figure("b3-04-one-test-taken-away", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Four bars on an axis with factors of ten. With all tests the rate is 2 in ten billion, without the repair 120 times more, without the second look 4000 times more, without both 6000 times more. A pale bar for the product reaches 480,000 times.")
def one_away(c):
    page(c, FULL, 2.45)
    if not 0.99e-4 < LAW < 1.02e-4 or abs(LAW / 1.25e-6 - 80) > 1:
        raise ValueError("the product of the text does not come out")
    at = plot(c, 4.0, 1.25, 8.6, 4.45, (-10, -3), (0, 4), (-10, -8, -6, -4), (), "", "", grid=False, xwords=["$10^{-10}$", "$10^{-8}$", "$10^{-6}$", "$10^{-4}$"])
    words(c, 12.6, 0.35, "new mutations for one pair and one copying", "left")
    for k, (name, rate, times) in enumerate(RATES):
        v = 3.5 - k
        a, b = at(-10, v), at(math.log10(rate), v)
        words(c, 3.8, a[1], name, "left")
        if k == 3:
            p = at(math.log10(LAW), v)
            c.polygon([(a[0], a[1] - 0.36), (p[0], a[1] - 0.36), (p[0], a[1] + 0.36), (a[0], a[1] + 0.36)], fill=tint(INK, 0.85), color=INK, width=0.9, dash="dashed")
            words(c, p[0] - 0.1, a[1], "by the product", "left", "mutedtext")
        c.polygon([(a[0], a[1] - 0.26), (b[0], a[1] - 0.26), (b[0], a[1] + 0.26), (a[0], a[1] + 0.26)], fill=INK, color=None)
        if k < 3:
            words(c, b[0] + 0.15, a[1], r"$\times$ " + times, "right")
        else:
            words(c, b[0] - 0.1, a[1], r"\texttimes{} " + times, "left", "white")
