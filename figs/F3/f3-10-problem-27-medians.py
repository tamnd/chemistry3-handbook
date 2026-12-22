"""F3, Chapter 10, fig:odd-problem-27-medians. The middle one of three throws of a die, for all 27 sets."""

from fractions import Fraction
from itertools import product

from _f3_10 import FAR, READ, median, near, tint

from chb.figlib import WIDE, figure

SIDES = (-1, 0, 1)
MIDDLES = [median(s) for s in product(SIDES, repeat=3)]
assert [MIDDLES.count(v) for v in SIDES] == [7, 13, 7] and near(float(Fraction(14, 27)) ** 0.5, 0.72, 2)
SIGN = {-1: "$-1$", 0: "0", 1: "$+1$"}


@figure("f3-10-problem-27-medians", size=(WIDE, 1.9), kind="graph",
        alt="Three square tables of nine cells, one for each result of the first throw, minus 1, 0 and plus 1. The rows are the second throw, the "
            "columns the third. Each cell has the middle one of the three throws. In the first table five cells have minus 1, in the "
            "middle one seven cells have 0, and in the last five cells have plus 1.")
def medians(c):
    fill = {-1: tint(READ, 0.6), 0: "#FFFFFF", 1: tint(FAR, 0.65)}
    assert [sum(median((a, b, d)) == a for b in SIDES for d in SIDES) for a in SIDES] == [5, 7, 5]
    for k, a in enumerate(SIDES):
        x0 = 4.0 * k
        c.text((x0 + 1.35, 3.75), f"first throw {SIGN[a]}", pos="center", gap=0)
        for j, d in enumerate(SIDES):
            c.label((x0 + 0.45 + 0.9 * j, 3.05), SIGN[d], pos="center", size="footnotesize", color="muted")
        for i, b in enumerate(SIDES):
            y = 1.8 - 0.9 * i
            c.label((x0 - 0.35, y + 0.45), SIGN[b], pos="center", size="footnotesize", color="muted")
            for j, d in enumerate(SIDES):
                m = median((a, b, d))
                x = x0 + 0.9 * j
                c.polygon([(x, y), (x + 0.9, y), (x + 0.9, y + 0.9), (x, y + 0.9)], fill=fill[m], color="muted", width=0.5)
                c.label((x + 0.45, y + 0.45), SIGN[m], pos="center")
