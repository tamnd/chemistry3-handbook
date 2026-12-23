"""P3, Chapter 11, fig:osm-check-crossing. Ice and three liquids A, B and C."""

from _p3_11 import BRINE, ICE, R, SUGAR, T0, WATER, curve, draw, gap, graph, lna, page, words

from chb.figlib import WIDE, figure


@figure("p3-11-check-crossing", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Chemical potential of water minus that of ice from minus 8 to 2 degrees. Three falling lines A, B and C. A cuts the zero line at 0 degrees, B at about minus 1.9 degrees and C at about minus 5.6 degrees.")
def crossing(c):
    page(c, WIDE, 2.9)
    f = graph(c, (-8, 2), (-200, 200), (1.6, 1.25, 10.3, 6.4), list(range(-8, 3)), [-200, -100, 0, 100, 200], "temperature in °C", r"$\mu - \mu_\mathrm{ice}$ in J/mol", left=1.4)
    draw(c, f, [(-8, 0), (2, 0)], ICE, 2.4)
    words(c, *f(1.9, 26), "ice", ICE, pos="left")
    for name, below, col, t in (("A", 0, WATER, -7.1), ("B", 1.86, SUGAR, -7.1), ("C", 5.6, BRINE, -7.1)):
        ln = lna(below) if below else 0.0
        def g(t, ln=ln):
            return gap(T0 + t) + R * (T0 + t) * ln
        draw(c, f, curve(g, -8, 2), col, 2.0)
        words(c, *f(t, g(t) + 26), name, col, size="normalsize")
    assert abs(3 * 1.86 - 5.6) < 0.03
