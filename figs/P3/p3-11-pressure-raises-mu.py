"""P3, Chapter 11, fig:osm-pressure-mu. The potential of the water in sugar water of 0.1 mol/L against the extra pressure."""

from _p3_11 import HEAT, SUGAR, WATER, arrowhead, dot, draw, graph, page, words

from chb.figlib import WIDE, figure


@figure("p3-11-pressure-raises-mu", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Chemical potential of water against the extra pressure from 0 to 4 bar. Pure water without extra pressure is the zero line. In sugar water of 0.1 mole in a litre the line starts at minus 4.4 joules per mole and climbs by 1.8 for each bar. It reaches zero at 2.44 bar, the osmotic pressure.")
def press(c):
    page(c, WIDE, 2.9)
    vm, pi = 1.805, 0.1 * 0.08314462 * 293.15               # J/(mol bar) and bar, at 20 degrees
    assert round(pi, 2) == 2.44 and round(vm * pi, 1) == 4.4
    f = graph(c, (0, 4), (-6, 4), (1.3, 1.25, 10.2, 6.4), [0, 1, 2, 3, 4], [-6, -4, -2, 0, 2, 4], "extra pressure on the sugar water in bar", r"$\mu$ of the water, counted from pure water, in J/mol", left=1.0)
    draw(c, f, [(0, 0), (4, 0)], WATER, 2.2)
    draw(c, f, [(0, -vm * pi), (4, vm * (4 - pi))], SUGAR, 2.0)
    c.segment(tuple(f(pi, 0)), tuple(f(pi, -6)), color="muted", width=0.9, dash="dashed")
    dot(c, f(pi, 0), "ink", 0.1)
    dot(c, f(0, -vm * pi), SUGAR, 0.09)
    words(c, *f(0.15, 0.5), "pure water, no extra pressure", WATER, pos="right", size="footnotesize")
    words(c, *f(0.95, -3.9), "sugar water, 0.1 mol/L", SUGAR, pos="right", size="footnotesize")
    words(c, *f(pi + 0.08, -5.2), r"$\Pi = 2.44$ bar", pos="right")
    arrowhead(c, tuple(f(3.1, 0.05)), tuple(f(3.1, vm * (3.1 - pi) - 0.1)), HEAT, 1.2)
    words(c, *f(3.1, -0.55), "too much pressure:", HEAT, size="footnotesize")
    words(c, *f(3.1, -1.25), "water goes out", HEAT, size="footnotesize")
