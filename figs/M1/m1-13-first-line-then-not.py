"""M1, Chapter 13, fig:hrd-first-line-then-not. The simulated length of a band against the load, with the line through the first points."""

from _m1_13 import BAND, GREY, ONE, dot, graph, lines, page, words

from chb.figlib import FULL, figure


@figure("m1-13-first-line-then-not", size=(FULL, 2.8), kind="graph",
        alt="Length of a rubber band against the mass of paper from 0 to 160 grams, simulated. The first four points, 81 to 94 millimetres, lie near a dashed line. The later points lie above it, and the last one, "
            "120 millimetres at 160 grams, is 4 millimetres above the line.")
def line_first(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 170), (75, 125), (1.3, 1.3, 13.2, 6.3), [0, 40, 80, 120, 160], [80, 90, 100, 110, 120], "mass of the paper, g", "length of the band, mm", down=0.95)
    law = lambda m: 81 + 13 * m / 60  # noqa: E731
    assert BAND[-1][:2] == (160, 120)
    assert 120 - law(160) > 4
    f.curve(law, 0, 165, color=GREY, width=1.2, dash="dashed")
    for m, up, _ in BAND:
        dot(c, f(m, up), "circle", ONE, r=0.11)
    x, y = f(30, 100)
    lines(c, x, y, ["dashed: the line", "of the first points"], GREY)
    x, y = f(120, 117)
    words(c, x - 0.2, y, "simulated readings", ONE)
