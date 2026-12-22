"""F3, Chapter 10, fig:odd-two-decimals. The 24 results in the order of the table; six of them have two digits after the point."""

import math

from _f3_10 import FAR, FLOUR, PRINTED, READ, TWO_DIGITS, frame

from chb.figlib import FULL, figure

STEPS = (2, 4, 8, 16, 32)


@figure("f3-10-two-decimals", size=(FULL, 2.6), kind="graph",
        alt="The 24 results against their place in the table, on an axis with steps of a factor of 2. Eighteen dots are blue. Six "
            "are red-brown, side by side at the places 13 to 18: 5.28, 3.37, 3.03, 3.03, 28.95 and 3.77. All other dots lie between 2.2 and 3.8.")
def two_decimals(c):
    assert TWO_DIGITS == list(range(12, 18))
    f = frame(c, (0, 25), (0.85, 5), (0, 0, 6.0, 1.9), x="\\text{place}", y="w", yunit="µg/g",
              xticks=(1, 6, 12, 18, 24), yticks=[math.log2(v) for v in STEPS], yticklabels=[str(v) for v in STEPS])
    for i, (v, words) in enumerate(zip(FLOUR, PRINTED, strict=True)):
        two = i in TWO_DIGITS
        f.point(i + 1, math.log2(v), color=FAR if two else READ, r=2.6)
        if words in ("5.28", "28.95"):
            c.label(f(i + 1, math.log2(v)), words, pos="left", color=FAR, gap=5)
