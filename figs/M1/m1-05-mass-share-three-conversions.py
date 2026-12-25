"""M1, Chapter 5, fig:flr-mass-share-three-conversions. The share of the mass for three conversions."""

from _m1_05 import CASES, dot, graph, page, share, words

from chb.figlib import FULL, figure


@figure("m1-05-mass-share-three-conversions", size=(FULL, 3.0), kind="graph",
        alt="The share of the mass in percent against the length from 0 to 500 units. For 90 percent conversion a narrow hill of 3.9 percent stands at 10 units. For 98 percent a lower hill of 0.74 percent stands at 50 units. For 99.5 percent a flat hill of 0.18 percent has its top at 200 units and reaches beyond the right side.")
def hills(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 500), (0, 4), (1.2, 1.25, 12.6, 6.7), range(0, 501, 100), range(5), "length, units", "share of the mass, percent")
    for (p, colour, dash), top in zip(CASES, (10, 50, 200), strict=True):
        c.path([f(x, 100 * share(p, x)) for x in range(1, 501)], color=colour, width=1.8, dash=dash)
        dot(c, f(top, 100 * share(p, top)), colour=colour, r=0.09)
    words(c, *f(18, 3.75), r"90 \%, top at 10 units", pos="right", colour=CASES[0][1])
    words(c, *f(62, 0.98), r"98 \%, top at 50 units", pos="right", colour=CASES[1][1])
    words(c, *f(215, 0.48), r"99.5 \%, top at 200 units", pos="right", colour=CASES[2][1])
