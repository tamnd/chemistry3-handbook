"""P6, Chapter 5, fig:stp-check-motion. Check question: the heat of the motions of carbon dioxide without their names."""

from _p6_05 import FULL, STORE, graph, heat_of_co2, page, words

from chb.figlib import figure


@figure("p6-05-check-which-motion", size=(FULL, 2.9), kind="graph",
        alt="Three rising curves from 0 to 2000 kelvin. Curve a is highest, begins first and comes near 2. Curve b begins next and "
            "comes to 0.93. Curve c begins last and comes to 0.79.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.3, 12.9, 6.6), (0, 2000), (0, 2.15), [0, 500, 1000, 1500, 2000], [0, 1, 2], "$T$ / K", "heat of the motion / $R$")
    for i, name, x, y in ((1, "a", 700, 1.86), (2, "b", 700, 0.75), (3, "c", 1000, 0.32)):
        g.curve(lambda t, i=i: heat_of_co2(t)[i], 20, 2000, color=STORE, width=1.7)
        words(c, *g(x, y), name)
    assert round(heat_of_co2(2000)[2], 2) == 0.93 and round(heat_of_co2(2000)[3], 2) == 0.79, heat_of_co2(2000)
