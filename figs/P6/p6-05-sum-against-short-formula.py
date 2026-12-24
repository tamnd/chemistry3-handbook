"""P6, Chapter 5, fig:stp-short-formula. The full sum, the short formula, and the error in percent."""

from _p6_05 import ENERGY, FULL, GREY, MANY, SMALL, WAY, graph, page, rotor, words

from chb.figlib import figure


@figure("p6-05-sum-against-short-formula", size=(FULL, 2.9), kind="graph",
        alt="Left: the full sum begins at 1 and stays flat, then goes up beside the short formula, a straight line from 0, and "
            "stays one third above it. Right: the error of the short formula in percent, 26 percent too low at 1, 3.3 at 10 and "
            "0.3 at 100.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.1, 1.3, 6.2, 6.5), (0, 3), (0, 3.5), [0, 1, 2, 3], [0, 1, 2, 3], r"$T/\theta_\mathrm{r}$", r"$q_\mathrm{rot}$")
    g.curve(lambda x: rotor(x)[0], 0.02, 3, color=WAY, width=1.7)
    g.curve(lambda x: x, 0, 3, color=MANY, width=1.4, dash="dashed")
    words(c, *g(1.35, 2.35), "full sum", color=WAY)
    words(c, *g(2.2, 1.35), "short formula", color=MANY)
    e = graph(c, (8.3, 1.3, 13.0, 6.5), (0, 100), (0, 14), [0, 20, 40, 60, 80, 100], [0, 5, 10], r"$T/\theta_\mathrm{r}$",
              r"too low by / \%")

    def low(x):
        return 100 * (1 - x / rotor(x)[0])

    assert abs(low(10) - 3.3) < 0.05 and abs(low(100) - 0.33) < 0.01
    x0 = next(i / 1000 for i in range(1000, 5000) if low(i / 1000) < 14)
    pts = [x0 * (100 / x0) ** (i / 120) for i in range(121)]
    c.path([e(x, low(x)) for x in pts], color=ENERGY, width=1.7)
    c.segment(e(10, 0), e(10, low(10)), color=GREY, width=0.8, dash="dashed")
    c.circle(e(10, low(10)), 0.08, color=ENERGY, fill=ENERGY, width=0.8)
    words(c, *e(13, 4.6), r"3.3 \% at 10", pos="right", size=SMALL, color=GREY)
    c.circle(e(100, low(100)), 0.08, color=ENERGY, fill=ENERGY, width=0.8)
    words(c, *e(99, 1.5), r"0.3 \% at 100", pos="left", size=SMALL, color=GREY)
