"""M1, Chapter 5, fig:flr-calm-crowd. The running mean of the length for three rows of digits."""

import math

from _m1_05 import ONE, THREE, TWO, cut, graph, page, sheet, words

from chb.figlib import FULL, figure


@figure("m1-05-calm-crowd", size=(FULL, 2.9), kind="graph",
        alt="The mean length after each new chain against the number of chains, from 1 to 10,000 in factors of ten. Three lines begin at different heights and jump between about 3 and 20 units. After a hundred chains they are near 10, and after ten thousand chains they lie on the line at 10.")
def calm(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 4), (0, 25), (1.2, 1.25, 12.6, 6.45), range(5), range(0, 26, 5), "number of chains", "mean length, units", xl=["1", "10", "100", "1000", "10{,}000"])
    for seed, colour in ((39, ONE), (11, TWO), (5, THREE)):
        lengths = cut(sheet(seed, 130000))[0][:10000]
        total, pts = 0, []
        for k, n in enumerate(lengths, 1):
            total += n
            if k < 100 or k % (k // 60) == 0:
                pts.append((math.log10(k), total / k))
        assert abs(total / 10000 - 10) < 0.3
        c.path([f(x, min(y, 25)) for x, y in pts], color=colour, width=1.4)
    c.segment(f(0, 10), f(4, 10), color="ink", width=1.0, dash="dashed")
    words(c, *f(3.98, 11.6), "10 units", pos="left")
