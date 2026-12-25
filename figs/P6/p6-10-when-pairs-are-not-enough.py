"""P6, Chapter 10, fig:vir-not-enough. Argon at 300 K up to 1000 bar with one term and with two."""

from _p6_10 import FULL, GREY, MANY, NINE, PRESSED, R, WAY, graph, measured, page, words

from chb.figlib import figure


@figure("p6-10-when-pairs-are-not-enough", size=(FULL, 2.9), kind="graph",
        alt="Measured dots start at one, fall a little to 0.95 near 150 bar and rise to 1.66 at 1000 bar. The line with one "
            "term falls all the way to 0.63. The line with two terms follows the dots to about 300 bar and ends at 1.27.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.5, 1.3, 10.3, 6.1), (0, 1000), (0.5, 1.75), (0, 200, 400, 600, 800, 1000), (0.6, 0.8, 1.0, 1.2, 1.4, 1.6), "pressure / bar", "$pV_\\mathrm{m}/(RT)$")
    b, gas = dict(NINE)[300], 10 * R * 300
    c.segment(f(0, 1), f(1000, 1), color=GREY, width=0.9, dash="dashed")
    one = [(0, 1), *((p, 1 + b / v) for p, v in PRESSED)]
    two = [(0, 1), *((p, 1 + b / v + 1090 / v**2) for p, v in PRESSED)]
    end = {p: v for p, v in PRESSED}
    assert [round(q, 2) for q in (one[-1][1], two[-1][1], 1000 * end[1000] / gas)] == [0.63, 1.27, 1.66]
    c.path([f(*p) for p in one], color=WAY, width=1.8)
    c.path([f(*p) for p in two], color=MANY, width=1.8, dash="dashed")
    measured(c, [f(p, p * v / gas) for p, v in PRESSED if p % 40 == 0], r=0.065)
    words(c, 10.5, f(0, 1.65)[1], "measured", pos="right")
    words(c, 10.5, f(0, 1.27)[1], "pairs and", pos="right", color=MANY)
    words(c, 10.5, f(0, 1.27)[1] - 0.45, "groups of three", pos="right", color=MANY)
    words(c, 10.5, f(0, 1)[1], "ideal gas", pos="right", color=GREY)
    words(c, 10.5, f(0, 0.63)[1], "pairs only", pos="right", color=WAY)
