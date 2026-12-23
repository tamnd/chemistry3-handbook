"""P3, Chapter 11, fig:osm-problem-carrots. Change of the mass of sticks of a fresh and of an old carrot, invented numbers."""

from _p3_11 import STEAM, WATER, dot, draw, graph, page, words

from chb.figlib import WIDE, figure

SWEETNESS = (0, 0.15, 0.30, 0.45, 0.60)
FRESH, OLD = (12, 7, 2, -3, -7), (28, 19, 11, 3, -4)


@figure("p3-11-problem-two-carrots", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="Change of the mass in percent against the sugar in the water from 0 to 0.6 mole in a litre. Fresh carrot: 12, 7, 2, minus 3, minus 7. Old carrot: 28, 19, 11, 3, minus 4.")
def carrots(c):
    page(c, WIDE, 3.0)
    f = graph(c, (0, 0.65), (-10, 30), (1.3, 1.25, 10.3, 6.75), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [-10, 0, 10, 20, 30], "sugar in mol/L", "change of the mass in percent", left=1.0)
    for a, b, v, w in ((2, 3, 0.30, 0.36),):
        assert abs(v + 0.15 * FRESH[a] / (FRESH[a] - FRESH[b]) - w) < 1e-9
    assert round(0.45 + 0.15 * 3 / 7, 2) == 0.51
    draw(c, f, [(0, 0), (0.65, 0)], "ink", 1.2)
    for ys, col, hollow in ((FRESH, "#C2410C", False), (OLD, STEAM, True)):
        draw(c, f, list(zip(SWEETNESS, ys)), col, 1.8)
        for p in zip(SWEETNESS, ys):
            dot(c, f(*p), col, 0.095, hollow)
    words(c, *f(0.2, 19.5), "old and soft", STEAM, pos="right")
    words(c, *f(0.03, 5.0), "fresh", "#C2410C", pos="right")
    assert WATER
