"""B3, Chapter 14, chk:cpr-is-it-exact. Expected places for a guide of 20 letters against the count of wrong letters that are let through. Computed."""

import math

from _b3 import GREY, RNA, page
from _b3_01 import plot
from _b3_numbers import LETTERS
from chb.figlib import FULL, figure


@figure("b3-14-check-is-it-exact", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A graph with five crosses for 0, 1, 2, 3 and 4 wrong letters. On a scale from 0.0001 to 10,000 the crosses rise: the first lies a little above 0.0001, the second a little above 0.01, the third just under 1, the fourth between 1 and 100, the fifth a little above 100.")
def is_it_exact(c):
    page(c, FULL, 2.4)
    at = plot(c, 2.6, 1.1, 8.2, 4.3, (-0.4, 4.4), (-4, 4), [0, 1, 2, 3, 4], [-4, -2, 0, 2, 4], "wrong letters that are let through, at most", "expected places", ywords=["0.0001", "0.01", "1", "100", "10,000"])
    c.segment(at(-0.4, 0), at(4.4, 0), color=GREY, width=1.2, dash="dashed")
    for m in range(5):
        v = 2 * LETTERS["human, one set"] / 16 * sum(math.comb(20, i) * 3**i for i in range(m + 1)) / 4**20
        x, y = at(m, math.log10(v))
        c.segment((x - 0.13, y - 0.13), (x + 0.13, y + 0.13), color=RNA, width=1.8)
        c.segment((x - 0.13, y + 0.13), (x + 0.13, y - 0.13), color=RNA, width=1.8)
