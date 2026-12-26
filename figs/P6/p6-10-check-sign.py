"""P6, Chapter 10, fig:vir-check-sign. Three gases against the pressure, two of them real."""

from _p6_10 import ENERGY, GREY, NARROW, NINE, R, WAY, WELL, closed, graph, page, words

from chb.figlib import figure


@figure("p6-10-check-sign", size=(NARROW, 2.4), kind="graph",
        alt="Three straight lines start at one at zero pressure. Gas A rises to 1.04 at 20 bar, gas B falls to 0.94, and the "
            "ideal gas stays at one.")
def fig(c):
    page(c, NARROW, 2.4)
    f = graph(c, (1.6, 1.25, 10.4, 5.0), (0, 20), (0.92, 1.06), (0, 5, 10, 15, 20), (0.92, 0.96, 1.0, 1.04), "pressure / bar", "$pV_\\mathrm{m}/(RT)$")
    for name, b, color, dash in (("gas A", closed(WELL[0]), WAY, "solid"), ("ideal", 0, GREY, "dashed"), ("gas B", dict(NINE)[200], ENERGY, "solid")):
        y = 1 + b * 20 / (10 * R * 200)
        c.path([f(0, 1), f(20, y)], color=color, width=1.8, dash=dash)
        words(c, 10.55, f(0, y)[1], name, pos="right", color=color)
