"""P6, Chapter 12, fig:ups-six. The six rows of pulls and the free energy that a bell gives for each."""

from _p6_12 import BELLS, CLOSE, FACTOR, FULL, MANY, OPEN, SMALL, WAY, diamond, graph, measured, page, words

from chb.figlib import figure


@figure("p6-12-six-rows", size=(FULL, 3.1), kind="graph",
        alt="Six rows over the work from 100 to 120 kT. Filled points with bars: opening 110.9, 113.8 and 115.7, closing 108.7, 106.6 "
        "and 104.1. Diamonds from the bells lie between 108.1 and 111.1, close to a line at 110.3.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (4.2, 1.35, 12.9, 6.9), (99, 121), (0, 7), range(100, 121, 5), [], "work in $kT$", "")
    c.segment(g(110.3, 0), g(110.3, 7), color=FACTOR, width=1.6)
    words(c, *g(110.3, 7.35), "110.3", color=FACTOR)
    rowsum = [("opening", WAY, *v) for v in OPEN] + [("closing", MANY, *v) for v in CLOSE]
    for i, (s, color, m, w) in enumerate(rowsum):
        y = 6.4 - i
        speed = ("1.5", "7.5", "20")[i % 3]
        words(c, 3.95, g(0, y)[1], f"{i + 1}  {s}, {speed} pN/s", pos="left", size=SMALL, color=color)
        c.segment(g(m - w, y), g(m + w, y), color=color, width=1.6)
        for e in (m - w, m + w):
            p = g(e, y)
            c.segment((p[0], p[1] - 0.12), (p[0], p[1] + 0.12), color=color, width=1.6)
        measured(c, [g(m, y)], r=0.1)
        diamond(c, g(BELLS[i], 0)[0], g(0, y - 0.36)[1])
