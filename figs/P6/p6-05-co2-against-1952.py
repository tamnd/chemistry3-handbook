"""P6, Chapter 5, fig:stp-co2-1952. The heat capacity of carbon dioxide, computed and measured."""

from _p6_05 import DOUBT, ENERGY, FULL, GREY, SEEN_CO2, SMALL, graph, heat_of_co2, measured, page, words

from chb.figlib import figure


@figure("p6-05-co2-against-1952", size=(FULL, 3.0), kind="graph",
        alt="A line that rises from 3.89 at 200 kelvin to 4.97 at 400 kelvin, with four measured points at 243, 273, 323 and 363 "
            "kelvin, which all sit on the line.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.3, 12.9, 6.9), (200, 400), (3.8, 5.05), [200, 250, 300, 350, 400], [4, 4.5, 5], "$T$ / K", "$C_p$ / $R$")
    g.curve(lambda t: sum(heat_of_co2(t)), 200, 400, color=ENERGY, width=1.6)
    for t, v in SEEN_CO2:
        assert abs(sum(heat_of_co2(t)) / v - 1) < DOUBT
        measured(c, [g(t, v)])
        words(c, g(t, v)[0] - 0.2, g(t, v)[1] + 0.28, f"{v:.3f}", pos="left", size=SMALL)
    words(c, *g(300, 4.2), "computed from 667, 1333 and 2349 cm$^{-1}$", pos="right", color=ENERGY)
    words(c, *g(300, 4.07), "points: measured in 1952", pos="right")
    words(c, *g(300, 3.94), "The doubt is smaller than a point.", pos="right", size=SMALL, color=GREY)
