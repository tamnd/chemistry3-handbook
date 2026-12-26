"""M1, Chapter 2, fig:gnt-viscosity-number. Four solutions of an invented sample and the line back to zero."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, Graph, bold, dot, figure, page, say, says

LIMIT, SLOPE = 100, 4                                    # mL/g, and mL/g for each g/L


@figure("m1-02-viscosity-number", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A graph: the thickening divided by the mass in a litre, in millilitres per gram, against the mass in a litre from 0 to 9 grams. Four points at 2, 4, 6 and 8 rise from 108 to 132. A dashed line goes back to 100 at zero, and this value is the "
            "limiting viscosity number.")
def limit(c):
    page(c, FULL, 2.55)
    g = Graph(c, (1.3, 1.05, 9.4, 5.6), (0, 9), (80, 140))
    g.frame((80, 100, 120, 140), (0, 2, 4, 6, 8))
    g.names("grams in a litre", "thicker, divided by the mass, in mL/g")
    g.line([(2, LIMIT + 2 * SLOPE), (9, LIMIT + 9 * SLOPE)], CHAIN, 1.6)
    g.line([(0, LIMIT), (2, LIMIT + 2 * SLOPE)], CHAIN, 1.6, "dashed")
    for v in (2, 4, 6, 8):
        dot(c, g.x(v), g.y(LIMIT + SLOPE * v), 0.11)
    dot(c, g.x(0), g.y(LIMIT), 0.13, SMALL, False, 1.8)
    say(c, 9.7, 5.2, ["Chains that touch", "hinder each other."], pos="right", color=CHAIN)
    c.segment((g.x(0) + 0.18, g.y(LIMIT) - 0.1), (g.x(1.1), g.y(91)), color=GREY, width=0.8)
    say(c, g.x(1.2), g.y(89.5), bold("100 mL/g: each chain by itself"), pos="right", color=SMALL)
    says(c, 13.3, 1.4, "computed")
