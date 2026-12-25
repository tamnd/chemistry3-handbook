"""P6, Chapter 14, fig:top-where-line. An invented hill, and the count for a line at each place of it."""

from _p6_14 import cosh, curve, ENERGY, exp, FULL, graph, GREY, log, page, SMALL, sqrt, ten, WAY, words

from chb.figlib import figure


@figure("p6-14-where-to-put-the-line", size=(FULL, 3.3), kind="graph",
        alt="Two graphs over the same path. Above, a smooth hill of 8 kT with its top at 0. Below, on powers of ten, the counted "
        "crossings divided by the arrivals: 1 at the top and growing to both sides, 2.7 where the hill is 1 kT lower.")
def f(c):
    page(c, FULL, 3.3)
    high = 8
    hill = lambda x: high / cosh(x) ** 2
    up = graph(c, (1.6, 4.75, 12.6, 7.4), (-2, 2), (0, 9), [], (0, 4, 8), "", "energy in $kT$")
    low = graph(c, (1.6, 1.35, 12.6, 3.7), (-2, 2), (0, 3.6), range(-2, 3), range(4), "place of the line", "crossings to the right for each arrival",
                yticklabels=[ten(p) for p in range(4)])
    curve(c, up, hill, -2, 2, "ink", width=2.0)
    curve(c, low, lambda x: (high - hill(x)) / log(10), -2, 2, WAY, width=2.0)
    beside = -log(sqrt(high / (high - 1)) + sqrt(high / (high - 1) - 1))
    assert abs(hill(beside) - (high - 1)) < 1e-9 and f"{exp(1):.1f}" == "2.7"
    for x, color in ((0, ENERGY), (beside, GREY)):
        c.segment(up(x, 0), up(x, 8.8), color=color, width=1.6)
        c.segment(low(x, 0), low(x, 3.3), color=color, width=1.6)
    words(c, low(0, 0)[0] + 0.15, low(0, 2.75)[1], "1: the best line", pos="right", color=ENERGY)
    words(c, low(beside, 0)[0] - 0.15, low(0, 1.25)[1], "2.7", pos="left", color=GREY)
    words(c, *up(1.95, 8), "invented hill", pos="left", size=SMALL, color=GREY)
