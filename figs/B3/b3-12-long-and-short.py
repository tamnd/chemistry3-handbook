"""B3, Chapter 12, fig:pcr-long-and-short. Long strands 2n and short strands 2 * 2^n - 2 - 2n after n cycles, from one double strand."""

import math

from _b3 import GREY
from _b3_01 import plot, words
from _b3_12 import LONG_ONE, SHORT_ONE, page
from chb.figlib import FULL, figure


@figure("b3-12-long-and-short", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The number of single strands on a log scale against the cycle, from 1 to 30. The long ones rise slowly to 60. The short ones begin with 2 in cycle 2, pass the long ones in cycle 3 and reach two thousand million in cycle 30.")
def long_and_short(c):
    page(c, FULL, 2.7)
    at = plot(c, 2.3, 1.15, 8.6, 4.9, (0, 30), (0, 10), [0, 5, 10, 15, 20, 25, 30], [0, 2, 4, 6, 8, 10], "cycle", "single strands", ywords=["1", "$10^2$", "$10^4$", "$10^6$", "$10^8$", "$10^{10}$"])
    short = {n: 2 * 2**n - 2 - 2 * n for n in range(2, 31)}
    long = {n: 2 * n for n in range(1, 31)}
    for d, ink in ((long, "#5B7BD0"), (short, SHORT_ONE)):
        c.path([at(n, math.log10(v)) for n, v in d.items()], color=ink, width=1.2)
        for n, v in d.items():
            c.circle(at(n, math.log10(v)), 0.07, fill=LONG_ONE if d is long else ink, color=ink, width=0.6)
    words(c, 11.1, at(30, math.log10(60))[1], "long: 60", "right", "#3F63B5")
    words(c, 11.1, at(30, math.log10(short[30]))[1], r"short: $2.1 \times 10^9$", "right", SHORT_ONE)
    p = at(4, math.log10(22))
    c.segment(p, (p[0] + 0.9, p[1] + 1.3), color=GREY, width=0.7)
    words(c, p[0] + 0.95, p[1] + 1.5, "cycle 4: 22 and 8", "above")
