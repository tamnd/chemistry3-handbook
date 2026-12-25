"""P6, Chapter 11, fig:rdf-problem-two-liquids. Two samples of one substance at two temperatures (simulated)."""

from _p6_11 import ENERGY, MODEL, NARROW, WAY, graph, one, page, through, top, words

from chb.figlib import figure


@figure("p6-11-problem-two-liquids", size=(NARROW, 2.5), kind="graph",
        alt="Two curves against the distance from 0.2 to 1.2 nanometres. Curve A, solid, has a first peak of 2.9, a valley of "
            "0.6 and a second hill of 1.26. Curve B, dashed, has a first peak of 2.3 at nearly the same distance, and its "
            "later hills are weaker.")
def fig(c):
    page(c, NARROW, 2.5)
    f = graph(c, (1.1, 1.3, 11.2, 5.4), (0.2, 1.2), (0, 3.2), (0.2, 0.4, 0.6, 0.8, 1.0, 1.2), (0, 1, 2, 3), "distance $r$ / nm", "$g(r)$")
    one(c, f, "")
    a, b = MODEL["liquid-100"], MODEL["liquid-140"]
    print("A", top(a, 0.3, 0.45), "B", top(b, 0.3, 0.45), top(b, 0.45, 0.65, True), top(b, 0.6, 0.85))
    through(c, f, a, color=WAY, width=1.8)
    through(c, f, b, color=ENERGY, width=1.6, dash="dashed")
    words(c, f(0.42, 0)[0], f(0, 2.7)[1], "A", color=WAY, size="large")
    words(c, f(0.328, 0)[0], f(0, 1.9)[1], "B", color=ENERGY, size="large", pos="left")
