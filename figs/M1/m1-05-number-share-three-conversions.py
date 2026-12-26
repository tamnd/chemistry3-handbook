"""M1, Chapter 5, fig:flr-number-share-three-conversions. The share of the chains with x units for three conversions."""

from _m1_05 import CASES, dot, graph, num, page, words

from chb.figlib import FULL, figure


@figure("m1-05-number-share-three-conversions", size=(FULL, 3.0), kind="graph",
        alt="The share of the chains in percent against the length from 0 to 150 units, for three conversions. Each curve is highest at one unit and falls from there: from 10 percent for 90 percent conversion, from 2 percent for 98 and from 0.5 percent for 99.5 percent. The curve for 99.5 is nearly flat.")
def three(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 150), (0, 10), (1.2, 1.25, 12.6, 6.7), range(0, 151, 25), range(0, 11, 2), "length, units", "share of the chains, percent")
    for p, colour, dash in CASES:
        c.path([f(x, 100 * num(p, x)) for x in range(1, 151)], color=colour, width=1.8, dash=dash)
        dot(c, f(1, 100 * num(p, 1)), colour=colour, r=0.09)
    words(c, *f(12, 100 * num(0.9, 10) + 0.5), r"90 \%", pos="right", colour=CASES[0][1])
    words(c, *f(52, 1.35), r"98 \%", pos="right", colour=CASES[1][1])
    words(c, *f(130, 0.85), r"99.5 \%", pos="center", colour=CASES[2][1])
