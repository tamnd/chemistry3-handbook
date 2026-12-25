"""M1, Chapter 13, fig:hrd-first-line-then-not. The simulated length of a band against the load, with the line through the first points."""

from _m1_13 import BAND, GREY, ONE, dot, graph, lines, page, words

from chb.figlib import FULL, figure


@figure("m1-13-first-line-then-not", size=(FULL, 2.8), kind="graph",
        alt="Length of a rubber band against the mass of card from 0 to 100 grams, simulated. The first three points, 81 to 94 millimetres, lie near a dashed line. The later points lie above it, and the last one, "
            "121 millimetres at 100 grams, is 7 millimetres above the line.")
def line_first(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 106), (75, 125), (1.3, 1.3, 13.2, 6.3), [0, 20, 40, 60, 80, 100], [80, 90, 100, 110, 120], "mass of the card, g", "length of the band, mm", down=0.95)
    law = lambda m: 81 + 13 * m / 40  # noqa: E731
    assert BAND[-1][:2] == (100, 121)
    assert 7 < 121 - law(100) < 8
    f.curve(law, 0, 103, color=GREY, width=1.2, dash="dashed")
    for m, up, _ in BAND:
        dot(c, f(m, up), "circle", ONE, r=0.11)
    x, y = f(14, 103)
    lines(c, x, y, ["dashed: the line", "of the first points"], GREY)
    x, y = f(76, 118)
    words(c, x - 0.2, y, "simulated readings", ONE)
