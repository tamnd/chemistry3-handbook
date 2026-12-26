"""M1, Chapter 9, fig:cop-three-temperatures. The difference between chain and mixture at three temperatures, with the pairs of Wakiuchi and others 2026."""

from _m1_09 import GREY, ONE, THREE, TWO, WARM, chain_share, graph, page, words
from chb.figlib import FULL, figure


@figure("m1-09-three-temperatures", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three curves of the difference between chain and mixture for styrene and methyl methacrylate at 70, 80 and 90 degrees Celsius. All rise to about 0.1 at the left, cross nothing near the middle and fall to about minus 0.1 at the right. The curve of 70 degrees goes farthest.")
def three_temperatures(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 1), (-0.16, 0.16), (1.6, 1.25, 8.6, 6.1), [0, 0.25, 0.5, 0.75, 1], [-0.1, 0, 0.1], "share of styrene in the mixture", "share in the chain less share in the mixture", yl=["−0.1", "0", "0.1"])
    c.segment(f(0, 0), f(1, 0), color=GREY, width=1.0, dash="dashed")
    for k, (t, colour, dash) in enumerate(((70, ONE, "solid"), (80, THREE, "dashed"), (90, TWO, "dashdotted"))):
        c.path([f(j / 100, chain_share(j / 100, *WARM[t]) - j / 100) for j in range(101)], color=colour, width=1.8, dash=dash)
        y = 5.4 - 0.95 * k
        c.segment((9.1, y), (9.8, y), color=colour, width=1.8, dash=dash)
        words(c, 10.0, y, f"{t} °C", pos="right", colour=colour)
        words(c, 11.1, y, f"{WARM[t][0]} and {WARM[t][1]}", pos="right")
