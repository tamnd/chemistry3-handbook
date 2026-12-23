"""P3, Chapter 11, fig:osm-freeze. Ice and three brines: each line of water has its own crossing with the line of ice."""

from _p3_11 import BRINE, ICE, R, T0, WATER, curve, dot, draw, gap, graph, lna, lowering, minus, page, tint, words

from chb.figlib import FULL, figure


@figure("p3-11-freeze-the-brine", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Chemical potential of water minus that of ice from minus 14 to 4 degrees. The zero line is ice. Four falling lines are pure water and salt water with 1, 2 and 3 moles of salt in a kilogram. They cut the zero line at 0, minus 3.4, minus 6.9 and minus 10.8 degrees.")
def freeze(c):
    page(c, FULL, 3.2)
    f = graph(c, (-14, 4), (-350, 300), (1.6, 1.25, 11.3, 7.1), list(range(-14, 5, 2)), [-300, -200, -100, 0, 100, 200, 300], "temperature in °C", r"$\mu - \mu_\mathrm{ice}$ in J/mol", left=1.4)
    draw(c, f, [(-14, 0), (4, 0)], ICE, 2.4)
    draw(c, f, curve(lambda t: gap(T0 + t), -13.6, 4), WATER, 2.0)
    dot(c, f(0, 0), WATER, 0.09)
    words(c, *f(4.2, gap(T0 + 4)), "pure water", WATER, pos="right", size="footnotesize")
    words(c, *f(4.2, 0), "ice", ICE, pos="right", size="footnotesize")
    ends = []
    for m, k in ((1, 0.35), (2, 0.18), (3, 0.0)):
        below = lowering("NaCl", m)
        ends.append(round(below, 1))
        ln = lna(below)
        draw(c, f, curve(lambda t, ln=ln: gap(T0 + t) + R * (T0 + t) * ln, -14, 4), tint(BRINE, k), 1.9)
        dot(c, f(-below, 0), BRINE, 0.09)
        words(c, *f(-below - 0.4, -32), f"{minus(-below, 1)} °C", BRINE, size="footnotesize")
        words(c, *f(4.2, gap(T0 + 4) + R * (T0 + 4) * ln), f"{m} mol/kg", BRINE, pos="right", size="footnotesize")
    assert ends == [3.4, 6.9, 10.8], ends
    words(c, *f(-0.35, -32), "0 °C", WATER, size="footnotesize")
    words(c, *f(-13.8, -260), "below the line of ice: ice melts", "mutedtext", pos="right", size="footnotesize")
