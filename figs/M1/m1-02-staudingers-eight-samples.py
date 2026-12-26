"""M1, Chapter 2, fig:gnt-eight-samples. Table 6 of the lecture: the viscosity number against the number of units."""

from _m1_02 import CHAIN, FULL, GREY, LONG, ODD, SMALL, Graph, bold, dot, figure, page, say, says

GOOD = [r for r in LONG if r is not ODD]
SLOPE = sum(r[2] for r in GOOD) / sum(r[1] for r in GOOD)
assert round(SLOPE, 2) == 0.66


@figure("m1-02-staudingers-eight-samples", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A graph of the limiting viscosity number, up to 600 millilitres per gram, against the number of units, up to 850. Eight points: seven lie on or near a straight line through zero that ends at 780 units and 521. One open point at 145 units lies "
            "below the line, at 66.5.")
def eight(c):
    page(c, FULL, 2.95)
    g = Graph(c, (1.3, 1.05, 13.1, 6.6), (0, 850), (0, 600))
    g.frame(range(0, 601, 100), range(0, 801, 100))
    g.names("number of units $x$", "limiting viscosity number in mL/g")
    g.line([(0, 0), (850, 850 * SLOPE)], CHAIN, 1.5)
    for r in LONG:
        dot(c, g.x(r[1]), g.y(r[2]), 0.12, SMALL if r is ODD else CHAIN, r is not ODD, 1.8)
    say(c, g.x(700), g.y(535), bold("780 units, 521 mL/g"), pos="left", color=CHAIN)
    c.segment((g.x(153), g.y(58)), (g.x(265), g.y(40)), color=GREY, width=0.8)
    say(c, g.x(275), g.y(38), bold("one point lies low"), pos="right", color=SMALL)
    says(c, 13.1, 6.95, "measured")
