"""F4, Chapter 8, fig:chn-branch-counts. How many different branches there are with one to eight carbons, counted here."""

from functools import cache
from math import comb

from _f4_chain import SIDE, page, tint

from chb.figlib import FULL, figure


@cache
def count(n):
    """Branches with n carbons: the first one holds on to the chain, and up to three smaller branches hang on it."""
    if n == 0:
        return 1
    total = 0
    for a in range(n):
        for b in range(a, n):
            d = n - 1 - a - b
            if d < b:
                continue
            if a == b == d:
                total += comb(count(a) + 2, 3)
            elif a == b:
                total += comb(count(a) + 1, 2) * count(d)
            elif b == d:
                total += count(a) * comb(count(b) + 1, 2)
            else:
                total += count(a) * count(b) * count(d)
    return total


MANY = [count(n) for n in range(1, 9)]
assert MANY == [1, 1, 2, 4, 8, 17, 39, 89]


@figure("f4-08-branch-counts", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Bars for the number of different branches with one to eight carbons: 1, 1, 2, 4, 8, 17, 39 and 89. From three carbons on, each "
            "bar is about twice as high as the one before.")
def branch_counts(c):
    page(c, FULL, 1.9)
    for k, n in enumerate(MANY):
        x, h = 2.1 + 1.25 * k, 2.9 * n / MANY[-1]
        c.polygon([(x, 0.95), (x + 0.8, 0.95), (x + 0.8, 0.95 + h), (x, 0.95 + h)], fill=tint(SIDE, 0.55), color="ink", width=0.7)
        c.text((x + 0.4, 0.95 + h + 0.28), rf"\strut {n}", color=SIDE)
        c.label((x + 0.4, 0.62), str(k + 1), pos="center", tick=True)
    c.segment((1.8, 0.95), (12.0, 0.95), width=0.9)
    c.text((6.9, 0.2), r"\strut carbons in the branch", color="mutedtext")
    c.text((2.0, 3.9), r"\strut different branches", pos="right", gap=0, color="mutedtext")
