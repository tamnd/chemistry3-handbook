"""P6, Chapter 11, fig:rdf-from-rings. The measured S(Q) of water and the g(r) that comes from it."""

from _p6_11 import (ENERGY, FACTOR, FULL, RHO_WATER, SMALL, WARM, WATER, WATER_S, WAY, arrow, graph, one, page, pi, sin, through,
                    top, words)

from chb.figlib import figure


@figure("p6-11-from-rings-to-g", size=(FULL, 2.7), kind="graph",
        alt="Two graphs. Left: S(Q) against Q from 0 to 120 per nanometre. It starts low, has two tops at 21.0 and 29.5 and "
            "weaker waves. Right: g(r) from 0.2 to 0.8 nanometre, two lines. Both have the first peak at 0.280, the solid one "
            "2.6 high and the dashed one 2.2 high. Farther out they lie on each other. Under 0.24 both have a small false "
            "hill.")
def fig(c):
    page(c, FULL, 2.7)
    s = WATER_S[WARM]
    rho = RHO_WATER[WARM]
    f = graph(c, (1.2, 1.35, 6.2, 5.7), (0, 120), (0, 1.6), (0, 40, 80, 120), (0, 0.5, 1, 1.5), "$Q$ / per nm", "$S(Q)$")
    one(c, f, "")
    through(c, f, s, color=WAY, width=1.5)
    end = s[-1][0]
    def back(r):
        z = sum(q * q * (v - 1) * sin(q * r) / (q * r) * sin(pi * q / end) / (pi * q / end) * (b - a) / 2
                for (a, _), (q, v), (b, _) in zip([(0, 0), *s], s, [*s[1:], s[-1]]))
        return 1 + z / (2 * pi * pi * rho)
    ours = [(0.2 + 0.004 * i, back(0.2 + 0.004 * i)) for i in range(151)]
    print("ours", top(ours, 0.25, 0.32), "end", end)
    assert round(top(ours, 0.25, 0.32)[1], 1) == 2.2 and round(top(WATER[WARM], 0.25, 0.32)[1], 1) == 2.6
    f = graph(c, (8.0, 1.35, 13.0, 5.7), (0.2, 0.8), (0, 3), (0.2, 0.4, 0.6, 0.8), (0, 1, 2, 3), "$r$ / nm", "$g(r)$")
    through(c, f, WATER[WARM], color=FACTOR, width=1.8)
    through(c, f, [(x, max(0, v)) for x, v in ours], color=ENERGY, width=1.4, dash="dashed")
    c.segment((10.0, 5.2), (10.7, 5.2), color=FACTOR, width=1.8)
    words(c, 10.85, 5.2, "the authors", pos="right", size=SMALL)
    c.segment((10.0, 4.7), (10.7, 4.7), color=ENERGY, width=1.4, dash="dashed")
    words(c, 10.85, 4.7, "our program", pos="right", size=SMALL)
    arrow(c, (6.35, 3.6), (7.05, 3.6), width=1.5)
