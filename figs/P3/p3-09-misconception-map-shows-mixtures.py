"""P3, Chapter 9, fig:ice-no-zone. Melting as one point on the map and as a long step against the heat."""

from _p3_09 import ICE, LIQUID, SOLID, WATER, WORK, dot, draw, graph, page, words

from chb.figlib import FULL, figure


@figure("p3-09-misconception-map-shows-mixtures", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Left: a map with a walk at 1 atmosphere that crosses the line of melting at one point. Right: temperature against heat for one mole. It climbs to 0 degrees, stays level for 6.01 kilojoules, and climbs again. In the middle of the step half of the ice is water.")
def zone(c):
    page(c, FULL, 3.0)
    f = graph(c, (-20, 20), (0, 2), (1.1, 1.15, 5.7, 6.4), (-20, 0, 20), (0, 1, 2), "temperature in °C", "pressure in atm", left=0.95)
    P = lambda pts: [tuple(f(*q)) for q in pts]
    c.path(P([(-20, 0), (0, 0), (0, 2), (-20, 2)]), closed=True, fill=SOLID, color=None)
    c.path(P([(20, 0), (0, 0), (0, 2), (20, 2)]), closed=True, fill=LIQUID, color=None)
    draw(c, f, [(0, 0), (0, 2)], "ink", 2.4)
    c.arrow(tuple(f(-18, 1)), tuple(f(18, 1)), color=WORK, width=2.0)
    dot(c, f(0, 1), WORK, 0.14)
    words(c, *f(-10, 1.6), "ice", ICE, size="normalsize")
    words(c, *f(10, 1.6), "water", WATER, size="normalsize")
    words(c, *f(2, 0.7), "one point", WORK, pos="right")
    a, b = 0.0376 * 20, 0.0753 * 20
    end = a + 6.01 + b
    g = graph(c, (0, 9), (-20, 20), (7.6, 1.15, 13.0, 6.4), (0, 2, 4, 6, 8), (-20, 0, 20), "heat in kJ/mol", "temperature in °C", left=1.1)
    draw(c, g, [(0, -20), (a, 0)], ICE, 2.6)
    draw(c, g, [(a, 0), (a + 6.01, 0)], WORK, 2.6)
    draw(c, g, [(a + 6.01, 0), (end, 20)], WATER, 2.6)
    assert end < 9
    for x, t in ((0.0, "0"), (0.5, "half"), (1.0, "all")):
        q = g(a + 6.01 * x, 0)
        c.segment((q[0], q[1] - 0.12), (q[0], q[1] + 0.12), color=WORK, width=1.4)
        words(c, q[0] + (0.16 if x == 0 else 0), q[1] - 0.42, t, WORK, size="footnotesize")
    words(c, *g(a + 3.0, -9.5), "share of the water", WORK, size="small")
    words(c, *g(a + 3.0, 4.5), "6.01 kJ/mol", WORK, size="small")
