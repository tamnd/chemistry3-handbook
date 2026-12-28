"""M3, Chapter 13. The lives of ten equal bars of each of two aluminium alloys at 379 MPa."""

import math

from _m3 import BACK, COMPOSITE, CRACK, page, says, words
from _m3_13 import ALU, program

from chb.figlib import FULL, figure


@figure("m3-13-four-equal-bars", size=(FULL, 2.9), kind="graph",
        alt="Two rows of ten strokes over an axis with powers of ten. The bars of the alloy 24S-T3 lived from 73,000 to 180,000 "
            "loads. Seven of the ten bars of the alloy 75S-T6 lived less than 80,000 loads, two about 110,000, and one 361,800. A "
            "small triangle marks the mean of each row, 121,560 and 102,480 loads.")
def views(c):
    page(c, FULL, 2.9)
    from_a, from_b = program().ten("24S-T3"), program().ten("75S-T6")
    f = lambda n: 2.4 + 10.4 * (math.log10(n) - math.log10(4e4)) / 1
    for n in (40, 50, 60, 80, 100, 150, 200, 300, 400):
        c.segment((f(n * 1000), 1.5), (f(n * 1000), 1.62), width=0.9)
        words(c, f(n * 1000), 1.2, f"{n}")
    c.path([(2.1, 1.5), (13.1, 1.5)], arrow="->", width=1.0)
    words(c, 7.6, 0.7, "loads until the bar breaks, in thousands", colour="mutedtext")
    for y, runs, col, t in ((5.6, from_a, ALU, "24S-T3"), (3.1, from_b, COMPOSITE, "75S-T6")):
        words(c, 0.3, y + 0.4, t, pos="right", gap=0, colour=col)
        c.segment((2.3, y), (12.95, y), color="light", width=0.9, layer=BACK)
        seen = {}
        for n in sorted(runs):
            k = seen[n] = seen.get(n, 0) + 1
            x = f(n) + 0.07 * (k - 1)
            c.segment((x, y), (x, y + 0.8), color=col, width=2.2)
        m = f(sum(runs) / 10)
        c.polygon([(m, y - 0.06), (m - 0.14, y - 0.32), (m + 0.14, y - 0.32)], fill=CRACK, color=CRACK, width=0.6)
        words(c, m + 0.2, y - 0.3, "mean", pos="right", gap=0, colour=CRACK)
    assert min(from_a) == 73000 and max(from_a) == 180000 and sum(n < 80000 for n in from_b) == 7 and max(from_b) == 361800
    words(c, f(361800), 4.3, "one bar", colour=COMPOSITE)
    words(c, f(62000), 4.3, "seven bars", colour=COMPOSITE)
    says(c, 13.3, 0.25, "measured")
