"""T3, Chapter 5, fig:cbr-opening. The same kilogram of product with a bin of green salt, and with a cup of water."""

from _t3 import GONE, GREY, MASS, WATER, page, says, tint, words
from _t3_05 import BY_SALT, BY_WATER, OXYGEN, bin_

from chb.figlib import figure


@figure("t3-05-opening-two-bins", size=(5.3, 2.7), kind="drawing",
     alt="Two rows of things on two floors. On the left a block of one kilogram of product and a wide bin that is more than half full of green salt with a thin layer of water on it, 1.39 kg. On the right the same block and a bin with only a little water on its floor, 0.15 kg.")
def bins(c):
    page(c, 5.3, 2.7)
    y = 1.3
    for x, salt, wet, t in ((3.5, BY_SALT, BY_WATER, "with a metal salt"), (10.2, 0, OXYGEN, "with oxygen of the air")):
        c.segment((x - 3.0, y), (x + 3.0, y), color=GREY, width=1.0)
        a = 1.9
        c.polygon([(x - 2.7, y), (x - 2.7 + a, y), (x - 2.7 + a, y + a), (x - 2.7, y + a)], fill=tint(MASS, 0.55), color=MASS, width=1.0)
        words(c, x - 2.7 + a / 2, y + a / 2, ["1 kg"], colour="ink")
        at = bin_(c, x + 1.2, y + 0.04, 2.6, 2.9)
        s = a * a * salt / 2.75
        w = a * a * wet / (2.88 if salt else 2.62)
        b, m = y + 0.06, x + 1.2
        if s:
            c.polygon([(m - at(0) / 2 + 0.03, b), (m + at(0) / 2 - 0.03, b), (m + at(s) / 2 - 0.03, b + s), (m - at(s) / 2 + 0.03, b + s)], fill="#A8C3A0", color="#4B6B43", width=0.8)
            for i in range(18):
                u, v = (0.3 + 0.754878 * i) % 1, (0.569840 * i) % 1
                p = (m + (u - 0.5) * (at(0) - 0.4), b + 0.12 + v * (s - 0.24))
                c.segment((p[0] - 0.08, p[1] - 0.05), (p[0] + 0.08, p[1] + 0.05), color="#4B6B43", width=0.7)
        c.polygon([(m - at(s) / 2 + 0.03, b + s), (m + at(s) / 2 - 0.03, b + s), (m + at(s + w) / 2 - 0.03, b + s + w), (m - at(s + w) / 2 + 0.03, b + s + w)], fill=tint(WATER, 0.6), color=WATER, width=0.8)
        words(c, x, 5.2, t)
        words(c, x - 2.7 + a / 2, 0.8, "product")
        words(c, m, 0.8, f"{salt + wet:.2f} kg left over", colour=GONE)
    says(c, 13.2, 6.35, "computed from the formulas")
