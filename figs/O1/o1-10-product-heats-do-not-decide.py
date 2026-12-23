"""O1, Chapter 10, fig:alk-product-heats. Three shares of the two bromides: from the heats, from the hot tubes, from the cold tube."""

import math

from _o1_10 import GREY, HIGH, LOW, mid, page, tint, words
from _o1_numbers import FORMATION, ratio

from chb.figlib import FULL, figure

H, X0, W = 2.75, 4.7, 8.5
GAP = FORMATION["1-bromopropane"] - FORMATION["2-bromopropane"]
FROM_HEAT = ratio(GAP)
assert round(GAP, 1) == 6.5 and round(FROM_HEAT) == 14 and round(math.exp(6.5 / 2.48)) == 14
SHARES = [(["the heats alone,", "at 25 °C"], FROM_HEAT / (1 + FROM_HEAT), "14 to 1", ""),
          (["found, hot tubes,", "285 to 295 °C"], 0.547, r"54.7 \%", r"45.3 \%"),
          (["found, cold tube,", "more propene"], 1.0, "all of it", "")]


@figure("o1-10-product-heats-do-not-decide", size=(FULL, H), kind="graph",
        alt="Three bars of the same length, each split between 2-bromopropane and 1-bromopropane. The heats at 25 degrees Celsius would give 14 to 1. The "
            "hot tubes had 54.7 and 45.3 per cent. The cold tube had only 2-bromopropane.")
def shares(c):
    page(c, FULL, H)
    mid(c, "2-bromopropane", X0 + 0.7, 6.1, bond=0.6)
    words(c, X0 + 1.6, 6.05, "2-bromopropane", LOW, "right")
    mid(c, "1-bromopropane", X0 + 5.0, 6.1, bond=0.6)
    words(c, X0 + 6.1, 6.05, "1-bromopropane", HIGH, "right")
    for k, (lines, share, left, right) in enumerate(SHARES):
        y = 4.55 - 1.6 * k
        for j, t in enumerate(lines):
            words(c, X0 - 0.25, y + 0.21 - 0.42 * j, t, pos="left")
        cut = X0 + W * share
        c.rounded_rect(X0, y - 0.5, cut, y + 0.5, 0.02, color=LOW, width=0.8, fill=tint(LOW, 0.65))
        if share < 1:
            c.rounded_rect(cut, y - 0.5, X0 + W, y + 0.5, 0.02, color=HIGH, width=0.8, fill=tint(HIGH, 0.6))
        words(c, (X0 + cut) / 2, y, left)
        if right:
            words(c, (cut + X0 + W) / 2, y, right)
    words(c, X0 + W / 2, 0.3, "share of each bromide", GREY)
