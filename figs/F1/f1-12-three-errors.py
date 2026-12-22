"""F1, Chapter 12, fig:apx-three-errors. The errors of h from the data, the formula and the arithmetic, on a log scale."""

import math

from _f1_12 import EXACT, MORE, SHORT
from _f1_12c import SHARES, miss

from chb.figlib import FULL, figure, tint

DATA = 100 * (10 ** 0.0025 - 1)      # 0.005 in the pKa, half of it in the logarithm of h
FORMULA = miss(SHARES[1])
ARITHMETIC = 5e-8                    # percent: half a unit in the tenth digit, at most
assert (round(DATA, 2), round(FORMULA, 2)) == (0.58, 0.66)
X, UNIT = 5.2, 1.5


def at(percent):
    return X + UNIT * (math.log10(percent) + 9)


@figure("f1-12-three-errors", size=(FULL, 1.75), kind="graph",
        alt="Three bars on a scale of percent from ten to the minus 8 to 1. The data, the rounded p K a, reach 0.58 percent. The short formula reaches 0.66 "
            "percent. The arithmetic with ten digits ends below ten to the minus 7 percent.")
def three_errors(c):
    for e in (-8, -6, -4, -2, 0):
        x = at(10.0 ** e)
        c.segment((x, 0.2), (x, 5.2), color="#C9CDD1", width=0.6)
        c.label((x, 0.0), rf"10^{{{e}}}" if e else "1", pos="below", gap=3, size="footnotesize")
    c.text((at(1) + 1.6, -0.5), "percent", pos="center")
    for y, name, value, col, words in ((4.4, "data", DATA, MORE, "0.58"), (2.7, "short formula", FORMULA, SHORT, "0.66"), (1.0, "ten digits", ARITHMETIC, EXACT, "")):
        c.text((0, y), name, pos="right", gap=0)
        c.polygon([(X, y - 0.5), (at(value), y - 0.5), (at(value), y + 0.5), (X, y + 0.5)], fill=tint(col, 0.55), color=col, width=0.9)
        if words:
            c.label((at(value), y), words, pos="right", gap=8, color=col)
