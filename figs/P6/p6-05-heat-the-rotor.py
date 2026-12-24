"""P6, Chapter 5, fig:stp-heat-the-rotor. The still picture of the moving figure: the bars at T = 5 theta and the short formula."""

from _p6_05 import FULL, GREY, MANY, SMALL, WAY, exp, graph, page, rect, rotor, terms, words

from chb.figlib import figure

T = 5


@figure("p6-05-heat-the-rotor", size=(FULL, 3.1), kind="graph",
        alt="Bars of width 1 for J from 0 to 7 with the heights 1, 2.01, 1.51, 0.64, 0.16, 0.03 and nearly 0. A smooth curve goes "
            "through the tops. The sum of the bars is 5.35, and the area under the curve is 5.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.5, 1.35, 8.9, 7.1), (-0.6, 8), (0, 2.5), [0, 2, 4, 6, 8], [0, 1, 2], "$J$", "term of the level")
    w = terms(T, 8)
    q = rotor(T)[0]
    for j, v in enumerate(w):
        a, b = g(j - 0.42, 0), g(j + 0.42, v)
        rect(c, *a, *b, color=WAY, fill=WAY, k=0.7)
    g.curve(lambda x: (2 * x + 1) * exp(-x * (x + 1) / T), 0, 8, color=MANY, width=1.6, dash="dashed")
    assert round(q, 2) == 5.35
    x = 9.5
    words(c, x, 6.2, r"$T = 5\,\theta_\mathrm{r}$", pos="right")
    words(c, x, 5.2, f"all bars: {q:.2f}", pos="right", color=WAY)
    words(c, x, 4.5, "short formula: 5", pos="right", color=MANY)
    words(c, x, 3.5, "the bars are more", pos="right", size=SMALL, color=GREY)
    words(c, x, 3.1, "by a third of a state", pos="right", size=SMALL, color=GREY)
